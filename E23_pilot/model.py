"""Unchanged E1a-long Transformer/Block definitions."""
import torch
from torch import nn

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


