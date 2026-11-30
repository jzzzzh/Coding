"""最简 OPD：学生自采样轨迹上，对 teacher 做 token 级 reverse KL。"""
import torch
import torch.nn.functional as F


def opd_loss(student_logits, teacher_logits, mask=None):
    """
    student/teacher_logits: [B, T, V]，轨迹由学生 on-policy 采样得到。
    mask:                   [B, T]，1=有效生成 token（可选）。

    L = E_y~πθ [ Σ_t KL(πθ(·|s_t) || πT(·|s_t)) ]
    """
    # 1. 双方 log 概率
    student_log_probs = F.log_softmax(student_logits, dim=-1)
    teacher_log_probs = F.log_softmax(teacher_logits.detach(), dim=-1)

    # 2. Reverse KL：Σ_v πθ(v) (log πθ(v) − log πT(v))
    student_probs = student_log_probs.exp()
    kl = (student_probs * (student_log_probs - teacher_log_probs)).sum(dim=-1)

    # 3. 按 mask 平均
    if mask is None:
        loss = kl.mean()
    else:
        loss = (kl * mask).sum() / mask.sum().clamp_min(1.0)

    return loss


if __name__ == "__main__":
    torch.manual_seed(0)
    B, T, V = 2, 5, 16
    student_logits = torch.randn(B, T, V, requires_grad=True)
    teacher_logits = torch.randn(B, T, V)
    mask = torch.ones(B, T)
    loss = opd_loss(student_logits, teacher_logits, mask)
    loss.backward()
    print("opd_loss:", round(loss.item(), 4))
