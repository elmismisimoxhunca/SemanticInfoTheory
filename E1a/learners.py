"""E1 scratch-trained interpolated n-gram and decoder-only transformer."""
from collections import Counter
import math
import random
import time
import torch
from torch import nn
from torch.nn import functional as F
from common import CONFIG


def choose(logprobs, seed):
    best = max(logprobs)
    tied = [i for i, value in enumerate(logprobs) if value == best]
    return random.Random(seed).choice(tied), len(tied) > 1


def ngram(words, vocab, prefix, candidates, seed):
    k = CONFIG['ngram']['add_k']
    weights = CONFIG['ngram']['lambdas']
    uni = Counter(words)
    bi = Counter(zip(words, words[1:]))
    tri = Counter(zip(words, words[1:], words[2:]))
    u, v = prefix[-2:]
    size = len(vocab)
    prob = lambda count, total: (count + k) / (total + k * size)
    scores = []
    for w in candidates:
        p = (weights[0] * prob(tri[u, v, w], bi[u, v]) +
             weights[1] * prob(bi[v, w], uni[v]) +
             weights[2] * prob(uni[w], len(words)))
        scores.append(math.log(p))
    choice, tie = choose(scores, seed)
    return scores, choice, tie, None, None, 0


class Block(nn.Module):
    def __init__(self, d, heads, dropout):
        super().__init__()
        self.ln1 = nn.LayerNorm(d)
        self.attn = nn.MultiheadAttention(d, heads, dropout=dropout, batch_first=True)
        self.ln2 = nn.LayerNorm(d)
        self.mlp = nn.Sequential(nn.Linear(d, 4 * d), nn.GELU(), nn.Linear(4 * d, d), nn.Dropout(dropout))
        self.dropout = nn.Dropout(dropout)

    def forward(self, x):
        z = self.ln1(x)
        z, _ = self.attn(z, z, z, need_weights=False, is_causal=True, attn_mask=torch.ones(x.shape[1], x.shape[1], device=x.device, dtype=torch.bool).triu(1))
        x = x + self.dropout(z)
        return x + self.mlp(self.ln2(x))


class Transformer(nn.Module):
    def __init__(self, vocab_size, cfg):
        super().__init__()
        d = cfg['d_model']
        self.token = nn.Embedding(vocab_size, d)
        self.position = nn.Embedding(cfg['ctx'], d)
        self.dropout = nn.Dropout(cfg['dropout'])
        self.blocks = nn.ModuleList(Block(d, cfg['n_head'], cfg['dropout']) for _ in range(cfg['n_layer']))
        self.final_ln = nn.LayerNorm(d)
        self.head = nn.Linear(d, vocab_size)  # untied

    def forward(self, ids):
        x = self.dropout(self.token(ids) + self.position(torch.arange(ids.shape[1], device=ids.device)))
        for block in self.blocks:
            x = block(x)
        hidden = self.final_ln(x)
        return self.head(hidden), hidden


def transformer(words, vocab, probes, seed, cap=None):
    cfg = CONFIG['transformer']
    torch.manual_seed(seed)
    device = 'cuda' if torch.cuda.is_available() else 'cpu'
    model = Transformer(len(vocab), cfg).to(device)
    optimizer = torch.optim.AdamW(model.parameters(), lr=cfg['lr'], weight_decay=cfg['weight_decay'])
    index = {word: i for i, word in enumerate(vocab)}
    stream = torch.tensor([index[word] for word in words], device=device, dtype=torch.long)
    if len(stream) <= cfg['ctx']:
        raise ValueError('book shorter than context window')
    generator = torch.Generator(device=device).manual_seed(seed)
    steps = max(cfg['min_steps'], min(cfg['max_steps'], int(cfg['epochs'] * len(words) / (cfg['batch'] * cfg['ctx']))))
    if cap is not None:
        steps = min(steps, cap)
    trace = []
    model.train()
    for step in range(steps):
        start = torch.randint(0, len(stream) - cfg['ctx'], (cfg['batch'],), generator=generator, device=device)
        ids = stream[start[:, None] + torch.arange(cfg['ctx'], device=device)]
        targets = stream[start[:, None] + torch.arange(1, cfg['ctx'] + 1, device=device)]
        optimizer.param_groups[0]['lr'] = cfg['lr'] * min(1, (step + 1) / cfg['warmup_steps'])
        optimizer.zero_grad(set_to_none=True)
        logits, _ = model(ids)
        loss = F.cross_entropy(logits.reshape(-1, logits.shape[-1]), targets.reshape(-1))
        loss.backward()
        nn.utils.clip_grad_norm_(model.parameters(), cfg['grad_clip'])
        optimizer.step()
        trace.append(float(loss.detach()))
    model.eval()
    with torch.no_grad():
        all_probes = [probes['narrator'], *probes['heldout']]
        p = torch.tensor([[index[word] for word in probe['prefix']] for probe in all_probes], device=device)
        logits, hidden = model(p)
        log_probs = F.log_softmax(logits[:, -1], dim=-1)
        responses = []
        for row, probe in enumerate(all_probes):
            scores = log_probs[row, [index[word] for word in probe['candidates']]].cpu().tolist()
            choice, tie = choose(scores, seed)
            responses.append({'logprobs': scores, 'choice': choice, 'tie': tie})
        vector = hidden[0, -1].cpu().tolist()
    ema = trace[0]
    for value in trace[1:]:
        ema = 0.9 * ema + 0.1 * value
    summary = {'first20_loss': sum(trace[:20]) / min(20, len(trace)), 'final_loss_ema': ema}
    del model, optimizer, stream
    if device == 'cuda':
        torch.cuda.empty_cache()
    return responses, vector, summary, steps
