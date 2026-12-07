# Why ZIVO: restoration beyond natural photos
*2026-12-07*

All-in-one restoration models remove noise, blur, rain, haze and low light with one network. Since 2022 they have improved quickly: AirNet, PromptIR, AdaIR, MoCE-IR, and in 2025–2026 DFPIR, DACG-IR, EvoIR and UnSCAR. Almost all of them are trained and tested on natural photos.

Scientific and industrial images are different:
- **Noise follows the instrument.** Fluorescence and camera sensors give signal-dependent Poisson-Gaussian noise (Foi et al., 2008). Scanning electron microscopes add shot noise plus scan-line stripes, drift and charging, which depend on detector, voltage, dwell time and sample (Goldstein et al., *Scanning Electron Microscopy and X-Ray Microanalysis*, 2018). Photo-trained models see none of the SEM effects in training.
- **Detail is evidence.** In a micrograph, an invented edge is a wrong measurement, not a pleasant texture.
- **Clean targets are rare.** Paired data comes from averaging many frames of a static scene, from simulation, or not at all.

The papers name these gaps themselves:
- TGPNet (arXiv 2604.02742) lists "insufficient modeling of degradation processes tailored to sensor-specific noise" as a limit of unified models.
- CWP-Net (arXiv 2603.03839) points to "biased estimation of degradation patterns".
- UniRes (arXiv 2506.05599) says generalisation to in-the-wild data "remains an unresolved problem".

ZIVO's aim is one model that restores images from many instruments, and is evaluated per instrument on real paired data where it exists.

What is in the repo today: the training and evaluation harness, the predecessor model (Axiom) vendored for a fair comparison, first candidate backbones, and the literature reviews behind these choices. What is not: a trained model or results. Those come next, and only with repeatable runs.
