import torch

def grpo_loss(new_log_probs,
              old_log_probs,
              ref_log_probs,
              rewards,
              beta=0.04,
              eps=0.2):

    # 1. 计算组内 Advantage
    mean = rewards.mean(dim=1, keepdim=True)
    std = rewards.std(dim=1, keepdim=True, unbiased=False)

    advantages = (rewards - mean) / (std + 1e-8)
    advantages = advantages.unsqueeze(-1)

    # 2. PPO Clip
    ratio = torch.exp(new_log_probs - old_log_probs)

    loss1 = ratio * advantages
    loss2 = torch.clamp(ratio, 1-eps, 1+eps) * advantages

    policy_loss = -torch.min(loss1, loss2).mean()

    # 3. KL Penalty
    log_ratio = ref_log_probs - new_log_probs
    kl = (torch.exp(log_ratio) - log_ratio - 1).mean()

    # 4. Total Loss
    loss = policy_loss + beta * kl

    return loss