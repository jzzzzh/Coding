"""最简 PPO：clipped surrogate + value。"""
import torch
import torch.nn as nn
import torch.nn.functional as F

EPS = 0.2


class ActorCritic(nn.Module):
    def __init__(self, n_act=4):
        super().__init__()
        self.fc = nn.Linear(1, 32)
        self.pi = nn.Linear(32, n_act)
        self.v = nn.Linear(32, 1)

    def forward(self, s):
        h = torch.tanh(self.fc(s))
        return self.pi(h), self.v(h).squeeze(-1)


def ppo_loss(model, s, a, r, old_logp, old_v):
    logits, v = model(s)
    dist = torch.distributions.Categorical(logits=logits)
    logp = dist.log_prob(a)
    adv = (r - old_v).detach()
    adv = (adv - adv.mean()) / (adv.std() + 1e-8)
    ratio = torch.exp(logp - old_logp)
    clip = torch.clamp(ratio, 1 - EPS, 1 + EPS)
    return -torch.min(ratio * adv, clip * adv).mean() + 0.5 * F.mse_loss(v, r)


if __name__ == "__main__":
    torch.manual_seed(0)
    model, opt = ActorCritic(), None
    opt = torch.optim.Adam(model.parameters(), lr=1e-2)
    rewards = torch.tensor([0.1, 0.2, 1.0, 0.3])  # 最优动作 = 2

    for step in range(100):
        s = torch.ones(32, 1)
        with torch.no_grad():
            logits, old_v = model(s)
            dist = torch.distributions.Categorical(logits=logits)
            a = dist.sample()
            old_logp = dist.log_prob(a)
            r = rewards[a] + 0.05 * torch.randn(32)
        loss = ppo_loss(model, s, a, r, old_logp, old_v)
        opt.zero_grad()
        loss.backward()
        opt.step()

    with torch.no_grad():
        p = F.softmax(model(torch.ones(1, 1))[0], dim=-1).squeeze()
    print("probs:", p.tolist(), "p(best)=", round(p[2].item(), 3))
