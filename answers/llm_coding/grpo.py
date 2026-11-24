"""最简 GRPO：无 Critic，组内相对优势 + PPO clip。"""
import torch
import torch.nn as nn
import torch.nn.functional as F

EPS, G = 0.2, 4  # clip 与组大小


class Policy(nn.Module):
    def __init__(self, n_prompt=16, n_act=4):
        super().__init__()
        self.emb = nn.Embedding(n_prompt, 32)
        self.head = nn.Linear(32, n_act)

    def forward(self, ids):
        return self.head(self.emb(ids))


def group_advantage(r, g=G):
    """A_i = (r_i - mean) / std，按组计算。"""
    x = r.view(-1, g)
    return ((x - x.mean(1, keepdim=True)) / (x.std(1, keepdim=True) + 1e-8)).view(-1)


def grpo_loss(policy, ids, a, old_logp, adv):
    dist = torch.distributions.Categorical(logits=policy(ids))
    ratio = torch.exp(dist.log_prob(a) - old_logp)
    clip = torch.clamp(ratio, 1 - EPS, 1 + EPS)
    return -torch.min(ratio * adv, clip * adv).mean()


if __name__ == "__main__":
    torch.manual_seed(0)
    policy = Policy()
    opt = torch.optim.Adam(policy.parameters(), lr=1e-2)
    n_act = 4

    for step in range(100):
        ids = torch.randint(0, 16, (8,)).repeat_interleave(G)  # 8 组 × G
        with torch.no_grad():
            dist = torch.distributions.Categorical(logits=policy(ids))
            a = dist.sample()
            old_logp = dist.log_prob(a)
            r = (a == ids % n_act).float()
            adv = group_advantage(r)
        loss = grpo_loss(policy, ids, a, old_logp, adv)
        opt.zero_grad()
        loss.backward()
        opt.step()

    with torch.no_grad():
        for pid in range(4):
            p = F.softmax(policy(torch.tensor([pid])), dim=-1).squeeze()
            print(f"prompt={pid} best={pid % n_act} p(best)={p[pid % n_act]:.3f}")
