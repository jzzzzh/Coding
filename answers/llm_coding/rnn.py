import torch
import torch.nn as nn


class RNN(nn.Module):
    """手写单层、单向 tanh RNN，不调用 nn.RNN。

    x: [B, T, input_size]；h0: [B, hidden_size]，默认全零。
    返回 output: [B, T, hidden_size] 和最后状态 h: [B, hidden_size]。
    教学版要求 T > 0，不处理 padding 或变长序列。
    """

    def __init__(self, input_size, hidden_size):
        super().__init__()
        self.hidden_size = hidden_size
        self.input_proj = nn.Linear(input_size, hidden_size)
        self.hidden_proj = nn.Linear(hidden_size, hidden_size)

    def forward(self, x, h0=None):
        if x.ndim != 3 or x.size(1) == 0:
            raise ValueError('x 必须为 [B, T, input_size]，且 T > 0')
        h = x.new_zeros(x.size(0), self.hidden_size) if h0 is None else h0
        outputs = []
        for xt in x.unbind(dim=1):
            # h_t = tanh(W_x x_t + W_h h_{t-1} + b)
            h = torch.tanh(self.input_proj(xt) + self.hidden_proj(h))
            outputs.append(h)
        return torch.stack(outputs, dim=1), h


if __name__ == '__main__':
    model = RNN(input_size=16, hidden_size=32)
    output, h = model(torch.randn(2, 10, 16))
    print(output.shape)  # [2, 10, 32]
    print(h.shape)  # [2, 32]，可接 Linear 做序列分类
