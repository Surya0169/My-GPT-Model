import torch
import torch.nn as nn
import torch.nn.functional as F


class MultiHeadAttention(nn.Module):
    """Causal self-attention with all heads computed in one batch."""

    def __init__(self, embed_dim, num_heads):
        super().__init__()
        assert embed_dim % num_heads == 0
        self.num_heads = num_heads
        self.qkv = nn.Linear(embed_dim, 3 * embed_dim, bias=False)
        self.proj = nn.Linear(embed_dim, embed_dim)
        self.dropout = nn.Dropout(0.1)

    def forward(self, x):
        B, T, C = x.shape
        q, k, v = self.qkv(x).chunk(3, dim=-1)
        # (B, T, C) -> (B, heads, T, head_size)
        q, k, v = (
            t.view(B, T, self.num_heads, -1).transpose(1, 2)
            for t in (q, k, v)
        )
        out = F.scaled_dot_product_attention(q, k, v, is_causal=True)
        out = out.transpose(1, 2).reshape(B, T, C)
        return self.dropout(self.proj(out))


class FeedForward(nn.Module):
    def __init__(self, embed_dim):
        super().__init__()

        self.net = nn.Sequential(
            nn.Linear(embed_dim, 4 * embed_dim),
            nn.GELU(),
            nn.Linear(4 * embed_dim, embed_dim),
            nn.Dropout(0.1)
        )

    def forward(self, x):
        return self.net(x)


class TransformerBlock(nn.Module):
    def __init__(self, embed_dim, num_heads):
        super().__init__()

        self.ln1 = nn.LayerNorm(embed_dim)

        self.attention = MultiHeadAttention(
            embed_dim,
            num_heads
        )

        self.ln2 = nn.LayerNorm(embed_dim)

        self.ffn = FeedForward(embed_dim)

    def forward(self, x):

        x = x + self.attention(
            self.ln1(x)
        )

        x = x + self.ffn(
            self.ln2(x)
        )

        return x


class GPT(nn.Module):
    def __init__(
        self,
        vocab_size,
        embed_dim,
        block_size=1024,
        num_heads=12,
        num_layers=12
    ):
        super().__init__()

        self.token_embedding = nn.Embedding(
            vocab_size,
            embed_dim
        )

        self.position_embedding = nn.Embedding(
            block_size,
            embed_dim
        )

        self.blocks = nn.Sequential(
            *[
                TransformerBlock(
                    embed_dim,
                    num_heads
                )
                for _ in range(num_layers)
            ]
        )

        self.ln_f = nn.LayerNorm(
            embed_dim
        )

        self.linear = nn.Linear(
            embed_dim,
            vocab_size
        )

    def forward(self, x):

        B, T = x.shape

        token_emb = self.token_embedding(x)

        positions = torch.arange(
            T,
            device=x.device
        )

        pos_emb = self.position_embedding(
            positions
        )

        x = token_emb + pos_emb

        x = self.blocks(x)

        x = self.ln_f(x)

        logits = self.linear(x)

        return logits