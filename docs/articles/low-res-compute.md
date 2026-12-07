# Process at low resolution, upsample late: the cost of where you compute
*2026-12-07*

For 2× super-resolution a network can upsample first and process at the output size, or process at the input size and upsample at the end. The second costs about 4× less per layer at the same width, because the feature maps have a quarter of the pixels.

We measured candidate backbones on one 1×128×128 input → 256×256 output (params counted, MACs from PyTorch FlopCounterMode with FFT ops not counted, forward latency per image at batch 4 on an Apple M3 GPU through MPS):

| Model | Params | GMAC | ms / image |
|---|---|---|---|
| Axiom FlagshipNet | 12.42 M | 18.04 | 110 |
| NAFNet U-Net, upsample first, width 32 | 1.52 M | 4.62 | 39 |
| Z-LR, width 32 (process at 128², PixelShuffle at the end) | 2.70 M | 2.11 | 16 |
| Z-LR, width 16 | 0.39 M | 0.31 | 8 |

These are cost numbers only. They say nothing about restoration quality until the models are trained on the same data with the same recipe, which is the next step. Latency on a laptop GPU through MPS is a rough guide; workstation numbers will follow.

Code: `src/zivo/arch/z_lr.py`. Measurement settings are in this article; the profiling script will be added to the repo.
