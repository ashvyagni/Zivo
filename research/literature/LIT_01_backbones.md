# Literature Part 1: Backbones

## Classical

**BM3D**
- Title: Image denoising by sparse 3D transform-domain collaborative filtering
- Authors: Kostadin Dabov et al.
- Year: 2007
- Venue: IEEE Transactions on Image Processing
- URL: https://doi.org/10.1109/TIP.2007.901238
- Code URL: UNVERIFIED
- Mechanism: Groups similar 2D image fragments into 3D arrays, applies a sparse transform-domain shrinkage model, and performs Wiener filtering before aggregation.
- Literature says: [VERIFIED] The DOI page was fetched in this run, but a detailed benchmark table was not inspected.
- Reported numbers: Not read; omitted.
- Limitations: Limited natural-image denoising coverage and computational cost are not reported here. Applicability to microscopy and SEM/TEM noise mixtures remains to be established.
- Relevance: Useful deterministic baseline and possible plug-in prior for ZIVO, especially for SEM/TEM repeat structures.
- Inference: A BM3D-only path is unlikely to cover mixed degradations without a task-conditioned wrapper.
- Verified: yes

## Efficient SR

**IMDN**
- Title: Lightweight Image Super-Resolution with Information Multi-distillation Network
- Authors: Zheng Hui et al.
- Year: 2019
- Venue: ACM Multimedia
- URL: https://arxiv.org/abs/1909.11856
- Code URL: https://github.com/Zheng222/IMDN
- Mechanism: Cascaded information multi-distillation blocks extract hierarchical features progressively and fuse them by contrast-aware channel attention.
- Literature says: [VERIFIED] The arXiv abstract and metadata were fetched in this run.
- Reported numbers: No detailed benchmark table was read; omitted.
- Limitations: Lightweight distillation and adaptive scale cropping need validation for microscopy scale factors and domain shifts.
- Relevance: Strong efficient-SR baseline for ZIVO hardware and deployment constraints.
- Inference: IMDN-style block distillation could reduce ZIVO inference cost, but quality must be measured on microscopy and semiconductor SR datasets.
- Verified: yes

**SAFMN**
- Title: Spatially-Adaptive Feature Modulation for Efficient Image Super-Resolution
- Authors: Long Sun et al.
- Year: 2023
- Venue: arXiv preprint
- URL: https://arxiv.org/abs/2302.13800
- Code URL: https://github.com/sunny2109/SAFMN
- Mechanism: A spatially adaptive feature modulation block processes features from a long-range perspective, followed by a convolutional channel mixer for local context and channel mixing.
- Literature says: [VERIFIED] The arXiv abstract and metadata were fetched in this run.
- Reported numbers: The abstract compares network size and compute with IMDN, but no detailed source table was inspected; omitted.
- Limitations: Performance on real-world and scientific-image SR remains unverified in this run.
- Relevance: Candidate compact backbone for ZIVO conditional SR and adaptive compute.
- Inference: Spatially adaptive modulation is compatible with ZIVO degradation-conditioned routing, but routing cost must be measured.
- Verified: yes

**RFDN / OmniSR**
- Status: UNVERIFIED
- Literature says: Candidate entries were identified from the brief, but primary-source IDs or pages could not be confirmed without adding an incorrect citation.
- Code URL: UNVERIFIED
- Reported numbers: Omitted.
- Relevance: Efficiency candidates pending verification.
- Verified: no

## State-space

**MambaIR**
- Title: MambaIR: A Simple Baseline for Image Restoration with State-Space Model
- Authors: Hang Guo et al.
- Year: 2024
- Venue: ECCV
- URL: https://arxiv.org/abs/2402.15648
- Code URL: https://github.com/csguoh/MambaIR
- Mechanism: Builds on the selective structured state-space Mamba design, adding local enhancement and channel-attention mechanisms to address local pixel forgetting and channel redundancy.
- Literature says: [VERIFIED] The arXiv abstract and metadata were fetched in this run.
- Reported numbers: The abstract claims up to 0.45 dB over SwinIR on image SR, but no benchmark table was inspected; omitted.
- Limitations: The local-enhancement needs and channel redundancy behavior must be tested on non-natural-image domains.
- Relevance: A plausible efficient global-context backbone for ZIVO due to linear-complexity state-space modeling.
- Inference: MambaIR should be tested at matched parameters and MACs against SwinIR and Restormer on ZIVO-specific SEM/TEM and fluorescence distributions.
- Verified: yes

**MambaIRv2 / VMamba-based restoration**
- Status: UNVERIFIED
- Literature says: Candidate names are in the requested brief, but no primary source page was successfully fetched and verified in this run.
- Code URL: UNVERIFIED
- Reported numbers: Omitted.
- Relevance: Potential state-space alternative, pending primary-source verification.
- Verified: no

## Transformer

**SwinIR**
- Title: SwinIR: Image Restoration Using Swin Transformer
- Authors: Jingyun Liang et al.
- Year: 2021
- Venue: ICCVW
- URL: https://arxiv.org/abs/2108.10257
- Code URL: https://github.com/JingyunLiang/SwinIR
- Mechanism: Residual Swin Transformer blocks combine local window attention and shifted-window interaction for shallow/deep feature extraction and reconstruction.
- Literature says: [VERIFIED] The arXiv abstract and metadata were fetched in this run.
- Reported numbers: No detailed benchmark table was read; omitted.
- Limitations: Window attention and patch resolution can impose data, memory, and edge-window dependencies.
- Relevance: Strong modern backbone candidate for ZIVO deblur, denoise, SR, and JPEG restoration.
- Inference: SwinIR provides a meaningful accuracy baseline, but ZIVO should compare it against linear-complexity and convolutional alternatives at matched compute.
- Verified: yes

**Restormer**
- Title: Restormer: Efficient Transformer for High-Resolution Image Restoration
- Authors: Syed Waqas Zamir et al.
- Year: 2022
- Venue: CVPR
- URL: https://arxiv.org/abs/2111.09881
- Code URL: https://github.com/swz30/Restormer
- Mechanism: Reorders attention to feature dimensions and uses a gated feed-forward network to capture global context with reduced spatial-resolution attention cost.
- Literature says: [VERIFIED] The arXiv abstract and metadata were fetched in this run.
- Reported numbers: No detailed benchmark table was read; omitted.
- Limitations: Channel attention and gated convolution may not capture all local structures as robustly as hybrid architectures.
- Relevance: Relevant to ZIVO high-resolution image restoration and modular task heads.
- Inference: Restormer is a candidate shared backbone if memory and throughput justify the Transformer cost.
- Verified: yes

**Uformer**
- Title: Uformer: A General U-Shaped Transformer for Image Restoration
- Authors: Zhendong Wang et al.
- Year: 2021
- Venue: CVPR
- URL: https://arxiv.org/abs/2106.03106
- Code URL: https://github.com/ZhendongWang6/Uformer
- Mechanism: A hierarchical U-shaped encoder-decoder uses local-enhanced-window Transformer blocks and a learnable multi-scale restoration modulator.
- Literature says: [VERIFIED] The arXiv abstract and metadata were fetched in this run.
- Reported numbers: No detailed benchmark table was read; omitted.
- Limitations: Window-local attention and decoder modulation require validation for small-feature microscopy images.
- Relevance: Directly combines U-Net-style hierarchy with Transformer context, relevant to ZIVO microscopy and semiconductor imagery.
- Inference: Uformer is the closest local/global Transformer analogue to ZIVO's modular design needs.
- Verified: yes

**HAT**
- Title: Activating More Pixels in Image Super-Resolution Transformer
- Authors: Xiangyu Chen et al.
- Year: 2023
- Venue: CVPR
- URL: https://arxiv.org/abs/2205.04437
- Code URL: https://github.com/XPixelGroup/HAT
- Mechanism: Combines channel attention and overlapping window-based self-attention to aggregate local and global information.
- Literature says: [VERIFIED] The arXiv abstract and metadata were fetched in this run.
- Reported numbers: No detailed benchmark table was read; omitted.
- Limitations: Primarily framed around super-resolution; compute scales with window overlap and model size.
- Relevance: Useful for ZIVO SR and detail reconstruction, especially when preserving fine SEM/TEM structures.
- Inference: HAT-like overlap may help high-frequency fidelity but should be benchmarked against efficient Mamba or CNN blocks.
- Verified: yes

## CNN

**DnCNN**
- Title: Beyond a Gaussian Denoiser: Residual Learning of Deep CNN for Image Denoising
- Authors: Kai Zhang et al.
- Year: 2017
- Venue: IEEE Transactions on Image Processing
- URL: https://arxiv.org/abs/1608.03981
- Code URL: https://github.com/cszn/DnCNN
- Mechanism: Residual learning with batch normalization predicts and removes noise; one model can handle denoising and, in reported experiments, other general image restoration tasks.
- Literature says: [VERIFIED] The arXiv abstract and metadata were fetched in this run.
- Reported numbers: No detailed benchmark table was read; omitted.
- Limitations: Gaussian-noise specialization and fixed architecture may not cover spatially structured or mixed degradations.
- Relevance: Simple residual-CNN baseline for ZIVO denoise heads.
- Inference: DnCNN is useful for controlled natural-image and synthetic microscopy noise baselines, but its blind Gaussian setup should be measured against Poisson, correlated, and mixed noise.
- Verified: yes

**FFDNet**
- Title: FFDNet: Toward a Fast and Flexible Solution for CNN based Image Denoising
- Authors: Kai Zhang et al.
- Year: 2018
- Venue: IEEE Transactions on Image Processing
- URL: https://arxiv.org/abs/1710.04026
- Code URL: https://github.com/cszn/FFDNet
- Mechanism: A tunable noise-level map conditions a network operating on downsampled sub-images, supporting a range of noise levels and spatially variant noise.
- Literature says: [VERIFIED] The arXiv abstract and metadata were fetched in this run.
- Reported numbers: No detailed benchmark table was read; the abstract's noise range and qualitative speed claim are not repeated as a ZIVO result.
- Limitations: Uses a supplied noise-level map and sub-image processing; noise estimation quality can affect output.
- Relevance: Directly relevant to ZIVO conditioning and spatially varying SEM/TEM noise.
- Inference: A calibrated noise-map or degradation embedding could generalize this conditioning idea to ZIVO mixed-restoration heads.
- Verified: yes

**IRCNN**
- Title: Learning Deep CNN Denoiser Prior for Image Restoration
- Authors: Kai Zhang et al.
- Year: 2017
- Venue: CVPR
- URL: https://arxiv.org/abs/1704.03264
- Code URL: https://github.com/cszn/ircnn
- Mechanism: Trains CNN denoisers and plugs them as priors into model-based variable-splitting optimization.
- Literature says: [VERIFIED] The arXiv abstract and metadata were fetched in this run.
- Reported numbers: Not read; omitted.
- Limitations: The optimization stack may be slower than direct end-to-end inference and depends on the forward degradation model.
- Relevance: Establishes a learned prior that can be reused across deblur, super-resolution, and denoise formulations.
- Inference: IRCNN-style priors map to a physics-informed ZIVO topology if the forward operator is stable and sufficiently known.
- Verified: yes

**MPRNet**
- Title: Multi-Stage Progressive Image Restoration
- Authors: Syed Waqas Zamir et al.
- Year: 2021
- Venue: CVPR
- URL: https://arxiv.org/abs/2102.02808
- Code URL: https://github.com/swz30/MPRNet
- Mechanism: Progressive multi-stage encoder-decoder stages exchange contextual and high-resolution features and use supervised per-pixel attention.
- Literature says: [VERIFIED] The arXiv abstract and metadata were fetched in this run.
- Reported numbers: No detailed benchmark table was read; omitted.
- Limitations: Multiple stages and lateral exchange increase implementation and runtime complexity.
- Relevance: A candidate modular multi-stage topology for deblur and mixed degradation.
- Inference: ZIVO could adopt a progressive refinement schedule only after measuring stage-level quality and latency.
- Verified: yes

**MIRNet**
- Title: Learning Enriched Features for Real Image Restoration and Enhancement
- Authors: Syed Waqas Zamir et al.
- Year: 2020
- Venue: ECCV
- URL: https://arxiv.org/abs/2003.06792
- Code URL: https://github.com/swz30/MIRNet
- Mechanism: Parallel multi-resolution streams exchange information while spatial and channel attention aggregate contextual and high-resolution features.
- Literature says: [VERIFIED] The arXiv abstract and metadata were fetched in this run.
- Reported numbers: Not read; omitted.
- Limitations: Multi-scale attention can add memory and compute; real-image behavior may be dataset-dependent.
- Relevance: Relevant to ZIVO spatial detail and context tradeoffs across natural and microscopy images.
- Inference: A simplified MIRNet-like branch could support shared spatial representations with task heads.
- Verified: yes

**NAFNet**
- Title: Simple Baselines for Image Restoration
- Authors: Liangyu Chen et al.
- Year: 2022
- Venue: ECCV
- URL: https://arxiv.org/abs/2204.04676
- Code URL: https://github.com/megvii-research/NAFNet
- Mechanism: A nonlinear activation-free baseline using multiplicative feature mixing and simplified blocks.
- Literature says: [VERIFIED] The arXiv abstract and metadata were fetched in this run.
- Reported numbers: The abstract reports 33.69 dB PSNR on GoPro and 40.30 dB PSNR on SIDD, but no source table was inspected; no result table is reproduced here.
- Limitations: Reduced activation complexity does not by itself establish SEM/microscopy generalization or low-resolution efficiency.
- Relevance: Strong compact CNN baseline for ZIVO deblur and denoise.
- Inference: NAFNet-like blocks are candidates for ZIVO's efficient shared stem, to be verified with MACs and energy measurements.
- Verified: yes

**U-Net**
- Title: U-Net: Convolutional Networks for Biomedical Image Segmentation
- Authors: Olaf Ronneberger et al.
- Year: 2015
- Venue: MICCAI
- URL: https://arxiv.org/abs/1505.04597
- Code URL: http://lmb.informatik.uni-freiburg.de/people/ronneber/u-net
- Mechanism: Contracting encoder, symmetric expanding decoder, and skip connections preserve context and precise spatial detail.
- Literature says: [VERIFIED] The arXiv abstract and metadata were fetched in this run.
- Reported numbers: Not read; omitted.
- Limitations: The original work targets segmentation rather than restoration and may require adaptation of outputs and losses.
- Relevance: Direct architectural precedent for ZIVO and the predecessor semiconductor Model 1.
- Inference: U-Net is the clearest recovery baseline for microscopy and SEM/TEM detail retention, but its skip architecture should be compared against restoration-specific variants.
- Verified: yes

**HINet**
- Title: HINet: Half Instance Normalization Network for Image Restoration
- Authors: Liangyu Chen et al.
- Year: 2021
- Venue: CVPR Workshops
- URL: https://arxiv.org/abs/2105.06086
- Code URL: https://github.com/megvii-model/HINet
- Mechanism: A two-subnetwork multi-stage design uses Half Instance Normalization Blocks.
- Literature says: [VERIFIED] The arXiv abstract and metadata were fetched in this run.
- Reported numbers: The abstract reports relative MAC/speed claims, but no detailed table was inspected; omitted.
- Limitations: Reported gains and speed depend on task, implementation, and hardware.
- Relevance: Offers normalization and multi-stage ideas for ZIVO efficient restoration.
- Inference: Half-instance normalization is an implementation option to test, not an assumed benefit on microscopy data.
- Verified: yes

**TV denoising / Rudin–Osher–Fatemi**
- Title: Nonlinear total variation based noise removal algorithms
- Authors: Leonid I. Rudin et al.
- Year: 1992
- Venue: Physica D
- URL: https://doi.org/10.1016/0167-2789(92)90242-F
- Code URL: UNVERIFIED
- Mechanism: Minimizes total variation regularization while enforcing data fidelity.
- Literature says: [VERIFIED] The DOI page was fetched in this run.
- Reported numbers: Not read; omitted.
- Limitations: Staircasing and loss of fine texture are known concerns, but no benchmark claim is added here.
- Relevance: Provides an interpretable regularizer for physics-informed or unrolled ZIVO stages.
- Inference: TV may help preserve edges and blocks in SEM/TEM data, but should be combined with learned texture priors.
- Verified: yes

**K-SVD**
- Title: Image denoising via sparse and redundant representations over trained dictionaries
- Authors: Michael Elad et al.
- Year: 2006
- Venue: IEEE Transactions on Signal Processing
- URL: https://doi.org/10.1109/TSP.2006.881199
- Code URL: UNVERIFIED
- Mechanism: Learns an overcomplete patch dictionary and sparse codes, using sparse synthesis for denoising.
- Literature says: [VERIFIED] The DOI page was fetched in this run.
- Reported numbers: Not read; omitted.
- Limitations: Dictionary and per-patch optimization may not scale as readily as convolutional networks.
- Relevance: Patch representations could serve as an interpretable ZIVO regularization baseline.
- Inference: Sparse patch priors are a plausible auxiliary branch for structured microscopy, not a standalone efficient backbone.
- Verified: yes

## Gaps and what was not checked

- BM3D, NLM, Wiener, Richardson-Lucy, and wavelet shrinkage primary sources were not all verified; classical entries are limited to works with fetched DOI pages.
- RIDNet, MIRNet-v2, GRL, DAT, ART, MambaIRv2, VMamba-based restoration, RFDN, and OmniSR could not be cited safely from confirmed primary-source pages in this run.
- Parameter counts, FLOPs/MACs, benchmark tables, and PSNR/SSIM numbers were not extracted and should not be inferred from abstract claims.
- ZIVO code behavior and predecessor recovery artifacts were not inspected for this literature-only file.
- No SEM, TEM, fluorescence, or semiconductor-specific benchmark coverage was confirmed for the works listed above.

