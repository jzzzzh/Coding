"""最简 DPO：离线偏好对 + 隐式奖励，无需 Critic / reward model。"""
import torch
import torch.nn.functional as F


def dpo_loss(policy_chosen_logps, policy_rejected_logps,
             ref_chosen_logps, ref_rejected_logps, beta=0.1):
    """
    各 logps 均为序列级对数概率之和，形状 [B]。
    L = -log σ( β · [(logπθ(yw)−logπref(yw)) − (logπθ(yl)−logπref(yl))] )
    """
    # 1. 隐式奖励：相对参考策略的 log-ratio
    chosen_reward = policy_chosen_logps - ref_chosen_logps
    rejected_reward = policy_rejected_logps - ref_rejected_logps

    # 2. 偏好间隔（Bradley-Terry）
    logits = beta * (chosen_reward - rejected_reward)

    # 3. DPO Loss
    loss = -F.logsigmoid(logits).mean()

    return loss


if __name__ == "__main__":
    torch.manual_seed(0)
    B = 8
    policy_w = torch.randn(B, requires_grad=True)
    policy_l = torch.randn(B, requires_grad=True)
    ref_w = policy_w.detach() - 0.5
    ref_l = policy_l.detach() + 0.5
    loss = dpo_loss(policy_w, policy_l, ref_w, ref_l)
    loss.backward()
    print("dpo_loss:", round(loss.item(), 4))
