"""GPT backbone with attention variants M0-M4 for AdaLoG.

Variants:
  full   (M0) - full causal attention (baseline)
  local  (M1) - sliding-window local attention (baseline)
  fixed  (M2) - fixed local/global pattern: even layers local, odd layers full (baseline)
  fusion (M3) - LoGo-style: all tokens get local attention; tokens selected by a learned
                gate additionally get global attention, and outputs are fused
                out = (1-p)*local + p*global. Adaptive threshold keeps global ratio near rho.
  hobr   (M4) - Hard One-Branch Routing: each token uses local-only OR global-only.
                Hard selection trained with straight-through estimator; same adaptive
                threshold budget as fusion.

Routing stats returned per layer: frac_global, gate_mean, b_th.
"""

from __future__ import annotations

import math

import torch
import torch.nn as nn


class MultiHeadAttention(nn.Module):
    def __init__(self, d: int, n_heads: int, dropout: float = 0.0):
        super().__init__()
        assert d % n_heads == 0, "d_model must be divisible by n_heads"
        self.n_heads = n_heads
        self.head_dim = d // n_heads
        self.qkv = nn.Linear(d, 3 * d, bias=False)
        self.proj = nn.Linear(d, d, bias=False)
        self.dropout = nn.Dropout(dropout)

    def forward(self, x: torch.Tensor, mask: torch.Tensor | None = None) -> torch.Tensor:
        b, t, _ = x.shape
        q, k, v = self.qkv(x).split(self.n_heads * self.head_dim, dim=-1)
        q = q.view(b, t, self.n_heads, self.head_dim).transpose(1, 2)
        k = k.view(b, t, self.n_heads, self.head_dim).transpose(1, 2)
        v = v.view(b, t, self.n_heads, self.head_dim).transpose(1, 2)
        att = (q @ k.transpose(-2, -1)) * (self.head_dim ** -0.5)
        if mask is not None:
            att = att.masked_fill(mask, float("-inf"))
        att = torch.softmax(att, dim=-1)
        att = self.dropout(att)
        out = (att @ v).transpose(1, 2).contiguous().view(b, t, -1)
        return self.proj(out)


class Block(nn.Module):
    def __init__(self, cfg: dict, layer_idx: int):
        super().__init__()
        d = int(cfg["d_model"])
        n_heads = int(cfg["n_heads"])
        max_len = int(cfg["max_len"])
        self.variant = cfg["variant"]
        self.layer_idx = layer_idx

        self.ln1 = nn.LayerNorm(d)
        self.attn_local = MultiHeadAttention(d, n_heads, float(cfg.get("dropout", 0.0)))
        self.attn_global = MultiHeadAttention(d, n_heads, float(cfg.get("dropout", 0.0)))

        if self.variant in ("fusion", "hobr"):
            self.gate = nn.Linear(d, 1, bias=False)
            self.selection = cfg.get("selection", "threshold")
            if self.selection == "threshold":
                self.register_buffer("b_th", torch.tensor(float(cfg.get("threshold_init", -5.0))))
                self.gamma = float(cfg.get("threshold_gamma", 0.0))
            elif self.selection != "topk":
                raise ValueError(f"unknown selection: {self.selection}")
            self.rho = float(cfg.get("rho", 0.2))

        self.ln2 = nn.LayerNorm(d)
        self.mlp = nn.Sequential(nn.Linear(d, int(cfg["d_ff"])), nn.GELU(), nn.Linear(int(cfg["d_ff"]), d))
        self.dropout = nn.Dropout(float(cfg.get("dropout", 0.0)))

        window = int(cfg.get("window", 32))
        wm = torch.triu(torch.ones(max_len, max_len, dtype=torch.bool), diagonal=1)
        if window > 1:
            wm = wm | torch.tril(torch.ones(max_len, max_len, dtype=torch.bool), diagonal=-(window - 1))
        self.register_buffer("window_mask", wm)
        self.register_buffer("causal_mask", torch.triu(torch.ones(max_len, max_len, dtype=torch.bool), diagonal=1))

    def forward(self, x: torch.Tensor, budget: float | None = None) -> tuple[torch.Tensor, dict, torch.Tensor | None]:
        stats: dict = {}
        aux: torch.Tensor | None = None
        h = self.ln1(x)
        t = h.shape[1]

        if self.variant == "full":
            o = self.attn_global(h, self.causal_mask[:t, :t])
        elif self.variant == "local":
            o = self.attn_local(h, self.window_mask[:t, :t])
        elif self.variant == "fixed":
            if self.layer_idx % 2 == 0:
                o = self.attn_local(h, self.window_mask[:t, :t])
            else:
                o = self.attn_global(h, self.causal_mask[:t, :t])
        elif self.variant in ("fusion", "hobr"):
            o_local = self.attn_local(h, self.window_mask[:t, :t])
            p = torch.sigmoid(self.gate(h))  # (b, t, 1)
            if self.selection == "topk":
                # Deterministic budget: exactly rho fraction of tokens get global attention.
                b, tt, _ = p.shape
                rho_now = self.rho if budget is None else float(budget)
                k = max(1, int(round(rho_now * b * tt)))
                topk_vals, topk_idx = torch.topk(p.reshape(b * tt), k)
                hard = torch.zeros_like(p.reshape(b * tt))
                hard.scatter_(0, topk_idx, 1.0)
                hard = hard.view(b, tt, 1)
                b_th_val = float(topk_vals[-1].detach().item())
                frac = k / (b * tt)
            else:  # threshold
                hard = (p > self.b_th).float()
                frac = float(hard.mean().item())
                if self.training and self.gamma > 0.0:
                    # Too many global tokens -> raise threshold; too few -> lower it.
                    sign = 1.0 if frac > self.rho else -1.0
                    self.b_th.data += self.gamma * sign
                b_th_val = float(self.b_th.item())
            selected = hard.squeeze(-1).bool()
            o_global = self.attn_global(h, self.causal_mask[:t, :t])
            aux = p.mean()

            if self.variant == "fusion":
                o = o_local.clone()
                ps = p.squeeze(-1)
                o[selected] = (1.0 - ps[selected, None]) * o_local[selected] + ps[selected, None] * o_global[selected]
            else:  # hobr
                g = p + (hard - p).detach()  # straight-through estimator
                o = (1.0 - g) * o_local + g * o_global

            stats["frac_global"] = frac
            stats["gate_mean"] = float(p.mean().item())
            stats["b_th"] = b_th_val
        else:
            raise ValueError(f"unknown variant: {self.variant}")

        x = x + self.dropout(o)
        x = x + self.dropout(self.mlp(self.ln2(x)))
        return x, stats, aux


class GPT(nn.Module):
    def __init__(self, cfg: dict):
        super().__init__()
        self.cfg = cfg
        self.tok = nn.Embedding(int(cfg["vocab_size"]), int(cfg["d_model"]))
        self.pos = nn.Embedding(int(cfg["max_len"]), int(cfg["d_model"]))
        self.drop = nn.Dropout(float(cfg.get("dropout", 0.0)))
        self.blocks = nn.ModuleList([Block(cfg, i) for i in range(int(cfg["n_layers"]))])
        self.ln_f = nn.LayerNorm(int(cfg["d_model"]))
        self.lm_head = nn.Linear(int(cfg["d_model"]), int(cfg["vocab_size"]), bias=False)

    def forward(self, x: torch.Tensor, budget: float | None = None) -> tuple[torch.Tensor, list[dict], torch.Tensor | None]:
        b, t = x.shape
        pos = torch.arange(t, device=x.device).unsqueeze(0)
        h = self.drop(self.tok(x) + self.pos(pos))
        stats: list[dict] = []
        aux_sum: torch.Tensor | None = None
        aux_count = 0
        for block in self.blocks:
            h, st, aux = block(h, budget)
            stats.append(st)
            if aux is not None:
                aux_sum = aux if aux_sum is None else aux_sum + aux
                aux_count += 1
        aux_mean = aux_sum / aux_count if aux_sum is not None else None
        return self.lm_head(self.ln_f(h)), stats, aux_mean
