import math

import torch
import torch.nn as nn


class my_mha(nn.Module):
    """Multi-Head Attention：Q/K/V 投影 -> 多头拆分 -> 注意力 -> 合并输出。"""

    def __init__(self, d_model, n_head):
        super().__init__()
        self.d_model = d_model
        self.n_head = n_head
        assert d_model % n_head == 0
        self.head_dim = d_model // n_head

        self.q_proj = nn.Linear(d_model, d_model)
        self.k_proj = nn.Linear(d_model, d_model)
        self.v_proj = nn.Linear(d_model, d_model)
        self.out_proj = nn.Linear(d_model, d_model)

    def split(self, x):
        # [B, L, d_model] -> [B, n_head, L, head_dim]
        B, L, _ = x.shape
        x = x.reshape(B, L, self.n_head, self.head_dim)
        return x.transpose(1, 2)

    def forward(self, q, k, v, mask=None):
        q = self.split(self.q_proj(q))
        k = self.split(self.k_proj(k))
        v = self.split(self.v_proj(v))

        score = torch.matmul(q, k.transpose(-1, -2)) / math.sqrt(self.head_dim)
        if mask is not None:
            score = score.masked_fill(mask, float("-inf"))

        weight = torch.softmax(score, dim=-1)
        out = torch.matmul(weight, v)
        out = out.transpose(1, 2).contiguous()
        B, L, _, _ = out.shape
        out = out.reshape(B, L, self.d_model)
        out = self.out_proj(out)
        return out, weight


class EncoderBlock(nn.Module):
    """Pre-LN Transformer：归一化 -> 注意力/MLP -> 残差。"""

    def __init__(self, d_model, n_head, d_ff):
        super().__init__()
        self.norm1 = nn.LayerNorm(d_model)
        self.attention = my_mha(d_model, n_head)
        self.norm2 = nn.LayerNorm(d_model)
        self.mlp = nn.Sequential(nn.Linear(d_model, d_ff), nn.GELU(),
                                 nn.Linear(d_ff, d_model))

    def forward(self, x):
        norm_x = self.norm1(x)
        attn_out, weight = self.attention(norm_x, norm_x, norm_x)
        x = x + attn_out
        return x + self.mlp(self.norm2(x))


class ViT(nn.Module):
    """简化 Vision Transformer 图像分类器，无预训练权重和 dropout。

    固定正方形图像 [B, in_channels, image_size, image_size] -> 类别 logits。
    Patch Embedding -> [CLS] + 位置编码 -> Encoder -> CLS 分类头。
    """

    def __init__(self, image_size=32, patch_size=8, in_channels=3,
                 num_classes=10, d_model=128, n_head=8, n_layer=2, d_ff=256):
        super().__init__()
        if image_size <= 0 or patch_size <= 0 or image_size % patch_size != 0:
            raise ValueError('image_size 必须为正数且能被正整数 patch_size 整除')
        if n_head <= 0 or d_model <= 0 or d_model % n_head != 0:
            raise ValueError('d_model 必须为正数且能被正整数 n_head 整除')
        if n_layer <= 0:
            raise ValueError('n_layer 必须大于 0')
        self.image_size = image_size
        self.in_channels = in_channels
        num_patches = (image_size // patch_size) ** 2
        # 不重叠卷积等价于逐 patch 展平后共享同一个线性投影。
        self.patch_embed = nn.Conv2d(in_channels, d_model, patch_size, stride=patch_size)
        self.cls_token = nn.Parameter(torch.zeros(1, 1, d_model))
        self.pos_embed = nn.Parameter(torch.randn(1, num_patches + 1, d_model) * 0.02)
        self.blocks = nn.ModuleList([
            EncoderBlock(d_model, n_head, d_ff) for _ in range(n_layer)
        ])
        self.norm = nn.LayerNorm(d_model)
        self.head = nn.Linear(d_model, num_classes)

    def forward_features(self, x):
        """返回全部视觉 token [B, N+1, D]，供分类或多模态模型使用。"""
        if x.ndim != 4 or tuple(x.shape[1:]) != (
                self.in_channels, self.image_size, self.image_size):
            raise ValueError('输入通道数和图像尺寸必须与构造参数一致')
        x = self.patch_embed(x).flatten(2).transpose(1, 2)  # [B, N, D]
        cls = self.cls_token.expand(x.size(0), -1, -1)
        x = torch.cat((cls, x), dim=1) + self.pos_embed  # [B, N+1, D]
        for block in self.blocks:
            x = block(x)
        return self.norm(x)

    def forward(self, x):
        return self.head(self.forward_features(x)[:, 0])  # CLS 汇聚整张图的信息


if __name__ == '__main__':
    model = ViT(image_size=32, patch_size=8, num_classes=10)
    print(model(torch.randn(2, 3, 32, 32)).shape)  # [2, 10]
