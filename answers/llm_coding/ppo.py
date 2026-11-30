"""最简 PPO：Critic 估计 advantage + clipped surrogate（对照 GRPO）。"""
import torch


def ppo_loss(new_log_probs, old_log_probs,
             rewards, values, eps=0.2):
    """
    new/old_log_probs: [B, T] 或 [B, G, T]
    rewards:           [B] 或 [B, G]
    values:            与 rewards 同形，Critic 对 state/response 的价值估计
    """
    # 1. Advantage = R - V（Critic 基线；GRPO 则用组内相对优势）
    advantages = (rewards - values).detach()
    advantages = (advantages - advantages.mean()) / (advantages.std() + 1e-8)

    # 2. 扩展维度，匹配 Token 级概率
    advantages = advantages.unsqueeze(-1)

    # 3. 新旧策略概率比
    ratio = torch.exp(new_log_probs - old_log_probs)

    # 4. PPO Clip
    loss1 = ratio * advantages
    loss2 = torch.clamp(ratio, 1 - eps, 1 + eps) * advantages

    # 5. Policy Loss
    loss = -torch.min(loss1, loss2).mean()

    return loss


if __name__ == "__main__":
    torch.manual_seed(0)
    B, T = 4, 8
    new_lp = torch.randn(B, T, requires_grad=True)
    old_lp = new_lp.detach() + 0.01 * torch.randn(B, T)
    rewards = torch.randn(B)
    values = torch.randn(B)
    loss = ppo_loss(new_lp, old_lp, rewards, values)
    loss.backward()
    print("ppo_loss:", round(loss.item(), 4))
