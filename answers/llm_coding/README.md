# 模型手写练习

本目录是 PyTorch 参考实现；`test/llm_coding/` 的同名空文件用于自己默写，
不是自动化测试。每个答案文件都可以独立运行，无需下载数据集或预训练权重。

建议顺序：CNN → RNN → LSTM → GRU → Self-Attention → MHA → Transformer → ViT → PPO → GRPO → DPO → OPD。
这里将经典神经网络一并放在 `llm_coding` 学习目录中；CNN 和 ViT 是视觉模型。

| 文件 | 学习重点 | 输入 → 输出 |
| --- | --- | --- |
| `cnn.py` | LeNet 风格简化 CNN：卷积、ReLU、池化、分类头 | `[B, C, H, W]` → `[B, 类别数]` |
| `rnn.py` | 手写 tanh 循环和隐藏状态 | `[B, T, I]` → 序列 `[B, T, H]`、末状态 `[B, H]` |
| `lstm.py` | 输入门、遗忘门、候选记忆、输出门，h/c 更新 | `[B, T, I]` → 序列及 `(h, c)` |
| `gru.py` | 重置门、更新门、候选状态 | `[B, T, I]` → 序列及末状态 |
| `vit.py` | Patch Embedding、CLS、可学习位置编码、手写多头注意力、Pre-LN Encoder | `[B, 3, S, S]` → `[B, 类别数]` |
| `ppo.py` | Critic 基线 A=R−V + clipped surrogate | logp / reward / value → policy loss |
| `grpo.py` | 无 Critic；组内相对优势 + 同款 clip | prompt 组采样 → policy update |
| `dpo.py` | 离线偏好对；隐式奖励 + log-sigmoid | chosen/rejected logp → preference loss |
| `opd.py` | 学生自采样 + 对 teacher 的 reverse KL | student/teacher logits → distill loss |

`B` 是 batch 大小，`T` 是序列长度，`I/H` 是输入/隐藏维度。循环模型
仅实现单层、单向、等长非空序列；不支持 padding mask。它们的状态形状
是 `[B, H]`，比 PyTorch 内置循环模型的 `[层数, B, H]` 少一维。
GRU 采用与 PyTorch 一致的 reset-after 变体，代码中标明了与原论文的区别。
ViT 固定图像大小，不做位置编码插值；默认是方便本机运行的小模型。

在项目根目录运行（已有 `.venv` 安装了 PyTorch）：

```sh
.venv/bin/python answers/llm_coding/cnn.py
.venv/bin/python answers/llm_coding/rnn.py
.venv/bin/python answers/llm_coding/lstm.py
.venv/bin/python answers/llm_coding/gru.py
.venv/bin/python answers/llm_coding/vit.py
.venv/bin/python answers/llm_coding/ppo.py
.venv/bin/python answers/llm_coding/grpo.py
.venv/bin/python answers/llm_coding/dpo.py
.venv/bin/python answers/llm_coding/opd.py
```

`ppo.py` / `grpo.py` / `dpo.py` / `opd.py`：最简对齐 loss。
PPO 用 Critic（A=R−V）+ clip；GRPO 用组内相对优势、无 Critic；
DPO 用离线偏好对；OPD 在学生轨迹上对 teacher 做 reverse KL。


CNN 和 ViT 返回原始 logits，可直接用于 `nn.CrossEntropyLoss`，无需先 softmax。
例如一次训练更新：

```python
import torch
from answers.llm_coding.cnn import CNN

model = CNN(num_classes=10)
optimizer = torch.optim.Adam(model.parameters(), lr=1e-3)
images = torch.randn(4, 1, 28, 28)
labels = torch.tensor([0, 1, 2, 3], dtype=torch.long)
optimizer.zero_grad()
loss = torch.nn.functional.cross_entropy(model(images), labels)
loss.backward()
optimizer.step()
```

循环模型返回隐藏特征，可接 `nn.Linear(hidden_size, num_classes)` 作为分类头；
文本任务需先用 `nn.Embedding` 将 token ID 转为 `[B, T, I]`。
示例与验证只证明结构及梯度可用，没有进行数据集训练或精度评测。

自动化验证单独放在 `checks/`，避免覆盖空白练习：

```sh
.venv/bin/python -m unittest discover -s checks -v
```

检查循环模型与 PyTorch 的数值一致性、初始状态、分段运行、反向传播，
以及 CNN/ViT 分类梯度、patch 数量与 ViT 非法尺寸输入。

## ViT + GPT 多模态模型

`vit_gpt.py` 将 ViT 和 GPT 组合为一个图像条件文本生成模型：

```text
图像 [B,3,S,S] → ViT 全部 token [B,P,Dv] → Linear [B,P,D]
                                                     ↓
文本 ID [B,T] → Embedding [B,T,D] → 拼接 [视觉前缀, 文本]
                                  → 位置编码 → GPT → 文本 logits [B,T,V]
```

`P` 包含 CLS 和全部 patch。ViT 通过 `forward_features()` 暴露视觉特征，
原来的分类接口保持可用。GPT 使用手写 Pre-LN Decoder Block，视觉前缀内部
双向可见，文本可读取全部图像 token 和当前及之前的文本，图像不能读取文本。

训练采用 teacher forcing：输入 `[BOS, w1, w2]`，标签为 `[w1, w2, EOS]`；
只对文本位置计算交叉熵。模型返回 logits，示例在文件末尾执行一次训练更新。
`generate()` 返回包含输入 prompt 的 token ID，支持 EOS 停止，并在生成时
只编码一次图像；文本注意力每步重新计算，没有 KV cache。

```sh
.venv/bin/python answers/llm_coding/vit_gpt.py
```

这是随机初始化的教学模型，没有预训练权重和 tokenizer，示例词表 ID 也是
人工构造的。用于真实图像描述时，需要 tokenizer、图像预处理和配对图文数据
训练。当前要求文本等长且无 padding，图像尺寸固定，prompt 与生成长度之和
不能超过 `max_text_len`。空白默写文件为 `test/llm_coding/vit_gpt.py`。

`checks/test_vit_gpt.py` 检查因果性、图像条件依赖、视觉梯度、逐步贪心生成、
EOS 停止和上下文长度限制。
