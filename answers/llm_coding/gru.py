import torch
import torch.nn as nn


class GRU(nn.Module):
    """手写单层、单向 GRU：重置门和更新门，无独立细胞状态。

    x: [B, T, input_size]；h0: [B, hidden_size]，默认全零。
    返回 output: [B, T, hidden_size] 和 h: [B, hidden_size]。
    教学版要求 T > 0，不处理 padding 或变长序列。
    """

    def __init__(self, input_size, hidden_size):
        super().__init__()
        self.hidden_size = hidden_size
        self.input_proj = nn.Linear(input_size, 3 * hidden_size)
        self.hidden_proj = nn.Linear(hidden_size, 3 * hidden_size)

    def forward(self, x, h0=None):
        if x.ndim != 3 or x.size(1) == 0:
            raise ValueError('x 必须为 [B, T, input_size]，且 T > 0')
        h = x.new_zeros(x.size(0), self.hidden_size) if h0 is None else h0
        outputs = []
        for xt in x.unbind(dim=1):
            xr, xz, xn = self.input_proj(xt).chunk(3, dim=-1)
            hr, hz, hn = self.hidden_proj(h).chunk(3, dim=-1)
            r = torch.sigmoid(xr + hr)
            z = torch.sigmoid(xz + hz)
            # 使用 PyTorch 的 reset-after 变体：r * (W_hn h + b_hn)。
            # 与原论文将 reset 放在隐状态线性投影之前的写法不同。
            n = torch.tanh(xn + r * hn)
            h = (1 - z) * n + z * h
            outputs.append(h)
        return torch.stack(outputs, dim=1), h


if __name__ == '__main__':
    model = GRU(input_size=16, hidden_size=32)
    output, h = model(torch.randn(2, 10, 16))
    print(output.shape)  # [2, 10, 32]
    print(h.shape)  # [2, 32]
