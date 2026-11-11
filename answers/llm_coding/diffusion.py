"""单文件基础 DDPM：只依赖 Python 标准库与 PyTorch。

运行：.venv/bin/python answers/llm_coding/diffusion.py --steps 100
包含时间条件 CNN、线性噪声调度、前向加噪、MSE 训练、完整反向采样。
使用程序生成的方块图像演示，不下载数据。短时间训练仅验证流程，不保证质量。
"""
import argparse

import torch
import torch.nn as nn
import torch.nn.functional as F


class NoisePredictor(nn.Module):
    """最小时间条件 CNN，预测与输入同形状的噪声 epsilon_theta(x_t, t)。

    这里不用 U-Net，方便学习 DDPM 公式；学习能力弱于常用的多尺度 U-Net。
    时间步通过可学习 Embedding 编码，再广播加到每个空间位置。
    """

    def __init__(self, image_channels=1, hidden_dim=32, timesteps=1000):
        super().__init__()
        self.time_embed = nn.Sequential(
            nn.Embedding(timesteps, hidden_dim), nn.SiLU(),
            nn.Linear(hidden_dim, hidden_dim),
        )
        self.conv_in = nn.Conv2d(image_channels, hidden_dim, 3, padding=1)
        self.conv_mid = nn.Conv2d(hidden_dim, hidden_dim, 3, padding=1)
        self.conv_out = nn.Conv2d(hidden_dim, image_channels, 3, padding=1)

    def forward(self, x, t):
        time = self.time_embed(t)[:, :, None, None]  # [B, D, 1, 1]
        h = F.silu(self.conv_in(x) + time)
        h = F.silu(self.conv_mid(h) + time)
        return self.conv_out(h)


class DDPM(nn.Module):
    """无条件 DDPM，使用 epsilon 预测参数化和固定后验方差。

    图像为浮点 [B, C, H, W]，训练数据推荐归一化到 [-1, 1]。
    代码时间下标 t=0,...,T-1 对应论文中的第 1,...,T 次加噪。
    因此 q_sample(x0, t=0) 仍有少量噪声；反向 t=0 后得到最终图像。
    """

    def __init__(self, image_channels=1, hidden_dim=32, timesteps=1000,
                 beta_start=1e-4, beta_end=0.02):
        super().__init__()
        if timesteps <= 0 or image_channels <= 0 or hidden_dim <= 0:
            raise ValueError('timesteps、image_channels、hidden_dim 必须大于 0')
        if not 0 < beta_start <= beta_end < 1:
            raise ValueError('噪声调度必须满足 0 < beta_start <= beta_end < 1')
        self.timesteps = timesteps
        self.image_channels = image_channels
        self.denoiser = NoisePredictor(image_channels, hidden_dim, timesteps)

        betas = torch.linspace(beta_start, beta_end, timesteps)
        alphas = 1 - betas
        alpha_bars = torch.cumprod(alphas, dim=0)
        alpha_bars_prev = torch.cat((torch.ones(1), alpha_bars[:-1]))
        # beta_tilde_t = beta_t * (1 - alpha_bar_{t-1}) / (1 - alpha_bar_t)
        posterior_variance = betas * (1 - alpha_bars_prev) / (1 - alpha_bars)
        # buffer 随 model.to(device) 移动、随 state_dict 保存，不参与训练。
        self.register_buffer('betas', betas)
        self.register_buffer('alphas', alphas)
        self.register_buffer('alpha_bars', alpha_bars)
        self.register_buffer('posterior_variance', posterior_variance)

    def _validate(self, x, t):
        if x.ndim != 4 or x.size(1) != self.image_channels or not x.is_floating_point():
            raise ValueError('图像必须是通道数匹配的浮点 [B, C, H, W]')
        if t.ndim != 1 or t.size(0) != x.size(0) or t.dtype != torch.long:
            raise ValueError('t 必须是每张图像对应一个时间步的 LongTensor [B]')
        if ((t < 0) | (t >= self.timesteps)).any():
            raise ValueError('时间步超出 [0, timesteps)')

    @staticmethod
    def _extract(schedule, t):
        return schedule[t].reshape(-1, 1, 1, 1)

    def forward(self, xt, t):
        """预测噪声，返回 [B, C, H, W]。"""
        self._validate(xt, t)
        return self.denoiser(xt, t)

    def q_sample(self, x0, t, noise=None):
        """闭式前向加噪：x_t = sqrt(alpha_bar_t)*x0 + sqrt(1-alpha_bar_t)*eps。"""
        self._validate(x0, t)
        noise = torch.randn_like(x0) if noise is None else noise
        if noise.shape != x0.shape:
            raise ValueError('noise 和图像形状必须一致')
        alpha_bar = self._extract(self.alpha_bars, t)
        return alpha_bar.sqrt() * x0 + (1 - alpha_bar).sqrt() * noise

    def training_loss(self, x0):
        """每张图随机抽时间步，以真实高斯噪声作为监督，优化简化 DDPM 损失。"""
        t = torch.randint(self.timesteps, (x0.size(0),), device=x0.device)
        noise = torch.randn_like(x0)
        xt = self.q_sample(x0, t, noise)
        return F.mse_loss(self(xt, t), noise)

    @torch.no_grad()
    def p_sample(self, xt, t, noise=None):
        """执行一步反向去噪；最后一步 t=0 不再添加随机噪声。"""
        predicted_noise = self(xt, t)
        alpha = self._extract(self.alphas, t)
        beta = self._extract(self.betas, t)
        alpha_bar = self._extract(self.alpha_bars, t)
        # mu_theta = (x_t - beta_t / sqrt(1-alpha_bar_t) * eps_theta) / sqrt(alpha_t)
        mean = (xt - beta / (1 - alpha_bar).sqrt() * predicted_noise) / alpha.sqrt()
        noise = torch.randn_like(xt) if noise is None else noise
        if noise.shape != xt.shape:
            raise ValueError('noise 和图像形状必须一致')
        std = self._extract(self.posterior_variance, t).clamp_min(0).sqrt()
        nonzero = (t > 0).reshape(-1, 1, 1, 1)
        return mean + nonzero * std * noise

    @torch.no_grad()
    def sample(self, batch_size=4, image_size=16):
        """从标准高斯开始，完整执行 T 次反向采样；返回未裁剪的图像张量。"""
        if batch_size <= 0 or image_size <= 0:
            raise ValueError('batch_size 和 image_size 必须大于 0')
        was_training = self.training
        self.eval()
        try:
            parameter = next(self.parameters())
            x = torch.randn(batch_size, self.image_channels, image_size, image_size,
                            device=parameter.device, dtype=parameter.dtype)
            for step in reversed(range(self.timesteps)):
                t = torch.full((batch_size,), step, device=x.device, dtype=torch.long)
                x = self.p_sample(x, t)
            return x
        finally:
            self.train(was_training)


def make_toy_images(batch_size, image_size, device):
    """生成黑底白色方块，取值为 -1 和 1；训练例子无需任何外部文件。"""
    images = torch.full((batch_size, 1, image_size, image_size), -1., device=device)
    side = image_size // 3
    starts = torch.randint(image_size - side + 1, (batch_size, 2)).tolist()
    for i, (row, col) in enumerate(starts):
        images[i, :, row:row + side, col:col + side] = 1.
    return images


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--steps', type=int, default=100, help='训练更新次数')
    parser.add_argument('--device', default='cpu', help='例如 cpu、cuda 或 mps')
    args = parser.parse_args()
    if args.steps < 0:
        parser.error('--steps 不能为负数')
    torch.manual_seed(7)
    # 为快速演示缩短到 100 个扩散步，并提高 beta_end，使终点接近纯噪声。
    # 常规训练可用默认 1000 步、beta_end=0.02，并增加训练次数。
    model = DDPM(hidden_dim=16, timesteps=100, beta_end=0.1).to(args.device)
    optimizer = torch.optim.Adam(model.parameters(), lr=1e-3)
    model.train()
    for step in range(args.steps):
        x0 = make_toy_images(8, 16, args.device)
        loss = model.training_loss(x0)
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
        if step == 0 or (step + 1) % 20 == 0:
            print(f'step {step + 1:3d} | noise MSE: {loss.item():.4f}')
    samples = model.sample(batch_size=4, image_size=16)
    print('采样形状:', tuple(samples.shape))  # [4, 1, 16, 16]
    print('采样值全部有限:', bool(torch.isfinite(samples).all()))
    print('训练与采样流程演示完成；短时间训练不代表已获得高质量生成能力。')


if __name__ == '__main__':
    main()
