import torch
import torch.nn as nn


class LSTM(nn.Module):
    """手写单层、单向 LSTM，显式实现四个门和细胞状态。

    x: [B, T, input_size]；state: (h0, c0)，各为 [B, hidden_size]。
    返回 output: [B, T, hidden_size] 和 (h, c)，默认初始状态全零。
    教学版要求 T > 0，不处理 padding 或变长序列。
    """

    def __init__(self, input_size, hidden_size):
        super().__init__()
        self.hidden_size = hidden_size
        # 一次投影同时计算四个门，顺序与 PyTorch 一致：i/f/g/o。
        self.input_proj = nn.Linear(input_size, 4 * hidden_size)
        self.hidden_proj = nn.Linear(hidden_size, 4 * hidden_size)

    def forward(self, x, state=None):
        if x.ndim != 3 or x.size(1) == 0:
            raise ValueError('x 必须为 [B, T, input_size]，且 T > 0')
        if state is None:
            h = x.new_zeros(x.size(0), self.hidden_size)
            c = x.new_zeros(x.size(0), self.hidden_size)
        else:
            h, c = state
        outputs = []
        for xt in x.unbind(dim=1):
            i, f, g, o = (self.input_proj(xt) + self.hidden_proj(h)).chunk(4, dim=-1)
            i = torch.sigmoid(i)  # 输入门：写入多少新信息
            f = torch.sigmoid(f)  # 遗忘门：保留多少旧记忆
            g = torch.tanh(g)     # 候选记忆
            o = torch.sigmoid(o)  # 输出门：暴露多少记忆
            c = f * c + i * g
            h = o * torch.tanh(c)
            outputs.append(h)
        return torch.stack(outputs, dim=1), (h, c)


if __name__ == '__main__':
    model = LSTM(input_size=16, hidden_size=32)
    output, (h, c) = model(torch.randn(2, 10, 16))
    print(output.shape)  # [2, 10, 32]
    print(h.shape, c.shape)  # [2, 32], [2, 32]
