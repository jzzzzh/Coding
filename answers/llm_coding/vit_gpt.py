"""教学版 ViT + GPT：图像 token 前缀 + 自回归文本，不依赖预训练权重。"""
import math

import torch
import torch.nn as nn
import torch.nn.functional as F

if __package__:
    from .vit import ViT
else:
    from vit import ViT  # 支持直接运行本文件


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


class GPTBlock(nn.Module):
    """Pre-LN Decoder Block，注意力沿用原来的 my_mha。"""

    def __init__(self, d_model, n_head):
        super().__init__()
        if d_model <= 0 or n_head <= 0 or d_model % n_head:
            raise ValueError('d_model 必须为正数且能被正整数 n_head 整除')
        self.attention = my_mha(d_model, n_head)
        self.norm1 = nn.LayerNorm(d_model)
        self.ffn = nn.Sequential(
            nn.Linear(d_model, 4 * d_model),
            nn.GELU(),
            nn.Linear(4 * d_model, d_model),
        )
        self.norm2 = nn.LayerNorm(d_model)

    def forward(self, x, mask=None):
        norm_x = self.norm1(x)
        attn_out, weight = self.attention(norm_x, norm_x, norm_x, mask)
        x = x + attn_out
        x = x + self.ffn(self.norm2(x))
        return x


class ViTGPT(nn.Module):
    """ViT 编码图像 -> 线性投影 -> 视觉前缀 + 文本 -> GPT -> 文本 logits。

    images: [B, 3, S, S]；input_ids: [B, T]，非空且等长，无 padding。
    返回 [B, T, vocab_size]；位置 t 的 logits 预测下一个文本 token。
    文本训练输入使用 [BOS, w1, ...]，标签使用 [w1, ..., EOS]。
    视觉前缀内部可双向交互；文本只能看全部视觉前缀和过去/当前文本。
    这是随机初始化的小型多模态架构，不是预训练 GPT 或现成图像描述系统。
    """

    def __init__(self, vocab_size, image_size=32, patch_size=8,
                 vision_dim=64, d_model=128, n_head=4,
                 vision_layers=2, gpt_layers=2, max_text_len=64):
        super().__init__()
        if max_text_len <= 0 or gpt_layers <= 0:
            raise ValueError('max_text_len 和 gpt_layers 必须大于 0')
        self.max_text_len = max_text_len
        self.vision = ViT(image_size=image_size, patch_size=patch_size,
                          d_model=vision_dim, n_head=n_head,
                          n_layer=vision_layers, d_ff=4 * vision_dim)
        self.vision.head = nn.Identity()  # 仅使用编码器，不保留分类头参数
        self.visual_proj = nn.Linear(vision_dim, d_model)
        self.token_embed = nn.Embedding(vocab_size, d_model)
        prefix_len = (image_size // patch_size) ** 2 + 1
        self.pos_embed = nn.Embedding(prefix_len + max_text_len, d_model)
        self.blocks = nn.ModuleList([GPTBlock(d_model, n_head) for _ in range(gpt_layers)])
        self.norm = nn.LayerNorm(d_model)
        self.lm_head = nn.Linear(d_model, vocab_size)

    def _decode(self, visual_tokens, input_ids):
        if input_ids.ndim != 2 or not 0 < input_ids.size(1) <= self.max_text_len:
            raise ValueError('input_ids 必须为 [B, T]，且 0 < T <= max_text_len')
        if input_ids.size(0) != visual_tokens.size(0):
            raise ValueError('图像和文本的 batch 大小必须一致')
        P = visual_tokens.size(1)
        x = torch.cat((visual_tokens, self.token_embed(input_ids)), dim=1)
        L = x.size(1)
        x = x + self.pos_embed(torch.arange(L, device=x.device))
        # True 表示不可见。视觉前缀双向，且不能读取任何文本。
        mask = torch.ones(L, L, dtype=torch.bool, device=x.device).triu(1)
        mask[:P, :P] = False
        for block in self.blocks:
            x = block(x, mask)
        return self.lm_head(self.norm(x[:, P:]))

    def forward(self, images, input_ids):
        visual_tokens = self.visual_proj(self.vision.forward_features(images))
        return self._decode(visual_tokens, input_ids)

    @torch.no_grad()
    def generate(self, images, input_ids, max_new_tokens=16, eos_id=None):
        """贪心解码，返回包含 prompt 的 token ID；无 KV cache，适合学习。

        每行遇到新生成的 EOS 后停止追加有效 token，并用 EOS 填充直到全批结束。
        input_ids 通常以 BOS 开头；本例不将 prompt 中的 EOS 视为已结束。
        """
        if max_new_tokens < 0:
            raise ValueError('max_new_tokens 不能为负数')
        if input_ids.ndim != 2 or input_ids.size(1) == 0:
            raise ValueError('input_ids 必须是非空的 [B, T]')
        if input_ids.size(1) + max_new_tokens > self.max_text_len:
            raise ValueError('prompt 与生成长度之和不能超过 max_text_len')
        if eos_id is not None and not 0 <= eos_id < self.token_embed.num_embeddings:
            raise ValueError('eos_id 必须在词表范围内')
        was_training = self.training
        self.eval()
        try:
            visual_tokens = self.visual_proj(self.vision.forward_features(images))
            ids = input_ids.clone()
            finished = torch.zeros(ids.size(0), dtype=torch.bool, device=ids.device)
            for _ in range(max_new_tokens):
                next_id = self._decode(visual_tokens, ids)[:, -1].argmax(-1)
                if eos_id is not None:
                    next_id = next_id.masked_fill(finished, eos_id)
                    finished = finished | (next_id == eos_id)
                ids = torch.cat((ids, next_id[:, None]), dim=1)
                if eos_id is not None and finished.all():
                    break
            return ids
        finally:
            self.train(was_training)


if __name__ == '__main__':
    torch.manual_seed(7)
    model = ViTGPT(vocab_size=32, vision_dim=32, d_model=64,
                   vision_layers=1, gpt_layers=1, max_text_len=16)
    images = torch.randn(2, 3, 32, 32)
    # 假设 BOS=1、EOS=2，中间 token 代表人工词表中的词。
    captions = torch.tensor([[1, 4, 5, 6, 2], [1, 7, 8, 9, 2]])
    optimizer = torch.optim.AdamW(model.parameters(), lr=1e-3)
    logits = model(images, captions[:, :-1])
    loss = F.cross_entropy(logits.reshape(-1, 32), captions[:, 1:].reshape(-1))
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()
    print('logits:', logits.shape)  # [2, 4, 32]
    print('一次训练更新的 loss:', round(loss.item(), 4))
    print('生成 token ID:', model.generate(images, captions[:, :1], 6, eos_id=2))
    print('随机数据只用于演示运行流程，生成结果不具有语义。')
