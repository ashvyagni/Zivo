import torch
import torch.nn as nn

from ..axiom.nafnet_blocks import LayerNorm2d


class MDTA(nn.Module):
    """Multi-Dconv head transposed attention (Restormer).

    Args:
        dim: number of input channels (C)
        num_heads: number of attention heads
        bias: whether conv layers use bias
    """

    def __init__(self, dim, num_heads, bias=False):
        super().__init__()
        self.num_heads = num_heads
        self.head_dim = dim // num_heads
        assert dim % num_heads == 0, "dim must be divisible by num_heads"

        self.qkv = nn.Conv2d(dim, dim * 3, kernel_size=1, bias=bias)
        self.qkv_dwconv = nn.Conv2d(
            dim * 3, dim * 3, kernel_size=3, stride=1, padding=1,
            groups=dim * 3, bias=bias,
        )
        self.project_out = nn.Conv2d(dim, dim, kernel_size=1, bias=bias)
        self.temperature = nn.Parameter(torch.ones(num_heads, 1, 1))

    def forward(self, x):
        b, c, h, w = x.shape

        qkv = self.qkv_dwconv(self.qkv(x))
        q, k, v = qkv.chunk(3, dim=1)

        q = q.reshape(b, self.num_heads, self.head_dim, h * w)
        k = k.reshape(b, self.num_heads, self.head_dim, h * w)
        v = v.reshape(b, self.num_heads, self.head_dim, h * w)

        q = q / torch.norm(q, dim=-1, keepdim=True).clamp(min=1e-8)
        k = k / torch.norm(k, dim=-1, keepdim=True).clamp(min=1e-8)

        attn = torch.matmul(q, k.transpose(-2, -1)) * self.temperature
        attn = attn.softmax(dim=-1)

        out = torch.matmul(attn, v)
        out = out.reshape(b, c, h, w)

        out = self.project_out(out)
        return out


class GDFN(nn.Module):
    """Gated-Dconv Feed-Forward Network (Restormer).

    Args:
        dim: number of input channels (C)
        ffn_expansion: expansion ratio for hidden dimension
        bias: whether conv layers use bias
    """

    def __init__(self, dim, ffn_expansion=2.66, bias=False):
        super().__init__()
        hidden_dim = int(dim * ffn_expansion)

        self.project_in = nn.Conv2d(dim, hidden_dim * 2, kernel_size=1, bias=bias)
        self.dwconv = nn.Conv2d(
            hidden_dim * 2, hidden_dim * 2, kernel_size=3, stride=1,
            padding=1, groups=hidden_dim * 2, bias=bias,
        )
        self.project_out = nn.Conv2d(hidden_dim, dim, kernel_size=1, bias=bias)

    def forward(self, x):
        x = self.project_in(x)
        x = self.dwconv(x)
        x1, x2 = x.chunk(2, dim=1)
        x = nn.functional.gelu(x1) * x2
        x = self.project_out(x)
        return x


class TransformerBlock(nn.Module):
    """Restormer Transformer block: attention + GDFN, each preceded by LayerNorm2d."""

    def __init__(self, dim, num_heads=1, ffn_expansion=2.66, bias=False):
        super().__init__()
        self.norm1 = LayerNorm2d(dim)
        self.attn = MDTA(dim, num_heads, bias=bias)
        self.norm2 = LayerNorm2d(dim)
        self.ffn = GDFN(dim, ffn_expansion=ffn_expansion, bias=bias)

    def forward(self, x):
        x = x + self.attn(self.norm1(x))
        x = x + self.ffn(self.norm2(x))
        return x
