"""E1a-long: the E1a transformer, unchanged, trained for a fixed long budget with in-memory probe checkpoints."""
import random
import torch
from torch import nn
from torch.nn import functional as F
from common import CONFIG


def choose(logprobs, seed):
    best = max(logprobs)
    tied = [i for i, value in enumerate(logprobs) if value == best]
    return random.Random(seed).choice(tied), len(tied) > 1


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


def ordered_probes(probes):
    """Fixed order used in every result: narrator, 16 held-out, then fact probes."""
    return [probes['narrator'], *probes['heldout'], *probes['facts']]


def score(model, probes, index, seed, device, full=False):
    """Score every probe in one right-padded batch; causal attention keeps padding inert."""
    rows = ordered_probes(probes)
    width = max(len(p['prefix']) for p in rows)
    ids = torch.full((len(rows), width), index['<pad>'], dtype=torch.long, device=device)
    for row, probe in enumerate(rows):
        ids[row, :len(probe['prefix'])] = torch.tensor([index[w] for w in probe['prefix']], device=device)
    was_training = model.training
    model.eval()
    with torch.no_grad():
        logits, _ = model(ids)
    model.train(was_training)
    last = torch.tensor([len(p['prefix']) - 1 for p in rows], device=device)
    log_probs = F.log_softmax(logits[torch.arange(len(rows), device=device), last], dim=-1).cpu()
    choices, margins, logprobs = [], [], []
    for row, probe in enumerate(rows):
        scores = log_probs[row, [index[w] for w in probe['candidates']]].tolist()
        choice, _ = choose(scores, seed)
        target = probe['target']
        choices.append(choice)
        margins.append(scores[target] - max(v for i, v in enumerate(scores) if i != target))
        logprobs.append(scores)
    out = {'choices': choices, 'margins': margins}
    if full:
        out['logprobs'] = logprobs
    return out


def transformer(words, vocab, probes, seed, cap=None, eval_every=None):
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
    steps = cfg['steps'] if cap is None else min(cfg['steps'], cap)
    every = eval_every or cfg['eval_every']
    trace, checkpoints, ema = [], [], None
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
        value = float(loss.detach())
        if len(trace) < 20:
            trace.append(value)
        ema = value if ema is None else 0.9 * ema + 0.1 * value
        if (step + 1) % every == 0 or step + 1 == steps:
            checkpoint = score(model, probes, index, seed, device, full=step + 1 == steps)
            checkpoint.update(step=step + 1, loss_ema=ema)
            checkpoints.append(checkpoint)
    summary = {'first20_loss': sum(trace) / len(trace), 'final_loss_ema': ema}
    del model, optimizer, stream
    if device == 'cuda':
        torch.cuda.empty_cache()
    return checkpoints, summary, steps
