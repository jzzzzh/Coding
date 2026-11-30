
import torch

def grpo_loss(new_log_probs, old_log_probs,
              rewards, eps=0.2):

    # 1. 组内计算 Advantage
    mean = rewards.mean(dim=1, keepdim=True)
    std = rewards.std(dim=1, keepdim=True, unbiased=False)

    advantages = (rewards - mean) / (std + 1e-8)

    # 2. 扩展维度，匹配 Token 级概率
    advantages = advantages.unsqueeze(-1)

    # 3. 新旧策略概率比
    ratio = torch.exp(new_log_probs - old_log_probs)

    # 4. PPO Clip
    loss1 = ratio * advantages
    loss2 = torch.clamp(ratio, 1-eps, 1+eps) * advantages

    # 5. Policy Loss
    loss = -torch.min(loss1, loss2).mean()

    return loss
