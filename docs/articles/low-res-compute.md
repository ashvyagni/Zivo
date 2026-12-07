# Process at low resolution, upsample late: the cost of where you compute
*2026-12-07*

For 2× super-resolution a network can upsample first and process at the output size, or process at the input size and upsample at the end. The second costs about 4× less per layer at the same width, because the feature maps have a quarter of the pixels.

Candidate backbones on one 1×128×128 input → 256×256 output. MACs come from PyTorch FlopCounterMode, with FFT ops not counted. Reproduce with `python -I scripts/profile_models.py`:

| Model | Params | GMAC |
|---|---|---|
| Axiom FlagshipNet | 12.42 M | 18.04 |
| NAFNet U-Net, upsample first, width 32 | 1.52 M | 4.62 |
| Z-LR, width 32 (process at 128², PixelShuffle at the end) | 2.70 M | 2.11 |
| Z-LR, width 16 | 0.39 M | 0.31 |

These are cost numbers only. They say nothing about restoration quality until the models are trained on the same data with the same recipe, which is the next step. MACs are not latency: memory traffic, FFTs and kernel launches matter too. Measured latency will be added with its script once it is taken on an otherwise idle GPU.

Code: `src/zivo/arch/z_lr.py`, `scripts/profile_models.py`.
