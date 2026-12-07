"""Z-LR: same-resolution U-Net backbone with a bicubic-residual SR tail.

Layout follows SmallNAFNet (stride-2 conv down, 1x1 conv + PixelShuffle up,
additive skips) but runs entirely at the input resolution; the 2x upscale is
produced only by the tail (conv + PixelShuffle) on top of a bicubic residual.
"""
import torch.nn as nn
import torch.nn.functional as F

from ..axiom.nafnet_blocks import NAFBlock


class ZLR(nn.Module):
    def __init__(self, in_ch=1, width=32, enc_blocks=(2, 2, 4), mid_blocks=4,
                 dec_blocks=(2, 2, 2), upscale=2, attn_levels=(), heads=(1, 2, 4, 8)):
        super().__init__()
        self.upscale = upscale
        self.attn_levels = tuple(attn_levels)
        # Lazy: restormer_blocks.py is written by a parallel worker.
        TransformerBlock = None
        if self.attn_levels:
            from .restormer_blocks import TransformerBlock

        def make_block(level, ch):
            if level in self.attn_levels:
                return TransformerBlock(ch, num_heads=heads[level])
            return NAFBlock(ch)

        self.intro = nn.Conv2d(in_ch, width, 3, 1, 1)
        self.encoders, self.downs = nn.ModuleList(), nn.ModuleList()
        ch = width
        for i, n in enumerate(enc_blocks):
            self.encoders.append(nn.Sequential(*[make_block(i, ch) for _ in range(n)]))
            self.downs.append(nn.Conv2d(ch, ch * 2, 2, 2))
            ch *= 2
        self.middle = nn.Sequential(*[make_block(len(enc_blocks), ch) for _ in range(mid_blocks)])
        self.ups, self.decoders = nn.ModuleList(), nn.ModuleList()
        for i, n in enumerate(dec_blocks):
            self.ups.append(nn.Sequential(nn.Conv2d(ch, ch * 2, 1, bias=False), nn.PixelShuffle(2)))
            ch //= 2
            self.decoders.append(nn.Sequential(*[make_block(i, ch) for _ in range(n)]))
        self.tail = nn.Conv2d(width, in_ch * upscale ** 2, 3, 1, 1)
        self.shuffle = nn.PixelShuffle(upscale) if upscale > 1 else None
        self.pad_to = 2 ** len(enc_blocks)

    def forward(self, x):
        h, w = x.shape[-2:]
        ph, pw = (-h) % self.pad_to, (-w) % self.pad_to
        inp = F.pad(x, (0, pw, 0, ph), mode='reflect') if (ph or pw) else x
        y = self.intro(inp)
        skips = []
        for enc, down in zip(self.encoders, self.downs):
            y = enc(y)
            skips.append(y)
            y = down(y)
        y = self.middle(y)
        for up, dec, skip in zip(self.ups, self.decoders, reversed(skips)):
            y = dec(up(y) + skip)
        y = self.tail(y)
        if self.shuffle is not None:
            y = self.shuffle(y)
        # Padding sits bottom/right, so the top-left h*upscale x w*upscale crop
        # is spatially aligned with the residual.
        y = y[..., :h * self.upscale, :w * self.upscale]
        if self.upscale == 1:
            return y + x
        return y + F.interpolate(x, scale_factor=self.upscale, mode='bicubic',
                                 align_corners=False)
