# Degradation Models

Scope: implementable forward models for natural, fluorescence, SEM, TEM/STEM, and semiconductor imaging. The equations are mathematical descriptions, not claims that a single model matches every instrument. Status: **SUPPORTED** where a canonical literature source is given; **PRELIMINARY** where instrument assumptions must be fitted.

## Notation

| Symbol | Meaning |
|---|---|
| `x` | latent clean signal or scene radiance |
| `y` | observed image after acquisition and processing |
| `h` | point-spread function (PSF); in frequency domain `H` |
| `H_d` | optical or defocus transfer function |
| `H_e` | electron-microscope contrast transfer function |
| `n` | additive or signal-dependent noise |
| `D_k` | sampling/downsampling operator for scale `k` |
| `B` | motion or exposure-accumulation blur operator |
| `eta` | additive Gaussian component after gain calibration |
| `a` | Poisson gain / variance slope |
| `sigma_r^2` | read-noise variance |
| `G` | camera gain and ISP gain matrix |
| `E` | charging/drift/scan-line artifact field |

## Poisson-Gaussian sensor noise

For a calibrated raw image, a heteroscedastic noise model is:

\[
 y = G(x + n_p) + n_r,\qquad
 n_p\sim\mathcal P(x),\qquad
 n_r\sim\mathcal N(0,\sigma_r^2)
\]

Equivalently, after gain normalization,

\[
\operatorname{Var}(y\mid x)=a x+\sigma_r^2
\]

where `a` includes quantum efficiency and gain, and `sigma_r^2` includes amplifier and quantization noise. Foi's affine variance model additionally fits clipped data and maps raw-camera variables through the camera transfer function.

**How to simulate**

1. Work in linear photons or calibrated raw values, not 8-bit sRGB.
2. Draw Poisson counts, `z ~ Poisson(gain * x)`.
3. Apply gain and read noise: `y = z/gain + N(0, sigma_r^2/gain^2)`.
4. Add fixed-pattern/dark components if known.
5. Quantize at the detector ADC depth and clip to the camera range.
6. Apply the ISP only when the target benchmark explicitly defines sRGB noise.

**Real-data deviations**

- Photon counts and read noise are correlated with sensor temperature, ISO, and analog gain.
- RAW channels have CFA and color-dependent gain; sRGB noise is mixed and clipped.
- Quantization, compression, glare, demosaicing, and nonlinearity invalidate a pure affine variance model.
- Spatial and temporal correlation can arise from pixels, ISP, binning, and correlated readout.

**Source:** A. Foi, 2008, “Practical Poissonian-Gaussian Noise Modeling and Fitting for Single-Image Raw-Data,” DOI: https://doi.org/10.1109/TIP.2008.2001399 — **VERIFIED** in this pass.

## Camera read noise and fixed pattern

\[
y = G(x)n_p + n_r + n_{FP}
\]

For one channel,

\[
n_{FP}(u,v)=n_{dark}(u,v)+n_{column}(v)+n_{row}(u)
\]

where `u,v` are pixel coordinates. Offset and gain correction is a separate affine calibration:

\[
y_{\mathrm{corrected}}=(y-n_{\mathrm{offset}})/g(u,v)
\]

**How to simulate:** fit per-pixel dark and gain maps from flat-field/dark captures or, for a synthetic benchmark, combine column offsets, row offsets, random PRNU gain noise, Poisson/Gaussian noise, and clipping.

**Real-data deviations:** PRNU and dark current scale with temperature and integration time; different ISO settings have different gain and noise response; dead pixels and hot pixels are outliers rather than Gaussian noise.

**Status:** **PRELIMINARY** until camera calibration data are supplied.

## Fluorescence microscopy: photon-limited noise and PSF

The forward model is:

\[
y = q(P(\mathrm{PSF}*x)+b)+n_r,
\]

where `P` is Poisson counting and `b` is background. In affine-photon form,

\[
\operatorname{Var}(y\mid x)=a x+b
\]

The optical PSF may be represented by:

\[
I(x,y,z)=x(x,y,z)*h_\mathrm{PSF}(x,y,z)
\]

and, for an ideal coherent/aberrated system, the OTF is `H=F(h)`.

**How to simulate:** generate linear fluorophore signal, convolve with a measured or synthetic 3D/2D PSF, add background, Poisson count noise, Gaussian read noise, optional bleaching/drift/blinking, and clip or quantize.

**Real-data deviations:** the PSF varies with depth, wavelength, objective, refractive index, and sample scattering; fluorophore blinking and bleaching violate independent noise assumptions; averaging frames for GT can retain motion and phototoxicity artifacts.

**Sources:**

- M. Weigert et al., 2018, “Content-aware image restoration: pushing the limits of fluorescence microscopy,” DOI: https://doi.org/10.1038/s41592-018-0216-7 — **VERIFIED**.
- S. Koho et al., 2019, “Fourier ring correlation simplifies image restoration in fluorescence microscopy,” DOI: https://doi.org/10.1038/s41467-019-11024-z — **VERIFIED**.

**Status:** **SUPPORTED** for the photon-limited forward model and PSF viewpoint; **PRELIMINARY** for any specific microscope PSF until calibration is supplied.

## SEM: shot noise, scan-line artifacts, drift, and charging

Start with:

\[
y(i,j)=q\left[H_{\mathrm{beam}}*(x(i,j)+b)\right]+n_{\mathrm{scan}}(i,j)+n_{P}(i,j)
\]

A usable count model is:

\[
I(i,j)\sim\mathcal P(\lambda(i,j)),\qquad
\lambda(i,j)=g(i,j)E_{sec}(i,j)+b
\]

Two common secondary-electron residual terms are:

\[
n_{\mathrm{line}}(j)=c_j,\qquad n_{\mathrm{drift}}(i,j)=T_{\delta(i,j)}x-x
\]

and charging can be modeled as a slowly varying field:

\[
\lambda(i,j)=g(i,j)E_{sec}(i,j)+E_{charge}(i,j)+b
\]

**How to simulate:** render a latent morphology/defect image, apply defocus/PSF-like blur, scale to secondary-electron counts, add Poisson noise, add horizontal/vertical gain or offset stripes, add sub-pixel drift or slow distortion, and optionally add space-varying charging bias.

**Real-data deviations:** SEM noise is detector-, sample-, voltage-, dwell-time-, magnification-, and scan-rate-dependent; Poisson counts may be correlated by detector electronics and image processing; charging produces nonlinear topographic contrast and not merely additive noise; dwell-time reduction often trades with drift and beam damage.

**Source:** J. Goldstein et al., 2018, “Scanning Electron Microscopy and X-Ray Microanalysis,” DOI: https://doi.org/10.1007/978-1-4939-6676-9 — **VERIFIED**. The book is used for electron-signal, charging, and instrument context; it does not specify a universal SEM denoising model.

**Status:** **PRELIMINARY** because no canonical SEM-denoising source was verified in this pass. Vendor instrument behavior should be calibrated per instrument.

## TEM/STEM: dose, detection, CTF, drift, and damage

A linear TEM/STEM forward approximation is:

\[
y=D_\mathrm{dose}[H_e(x)*n_{\mathrm{specimen}}]+n_d,
\]

with the contrast-transfer component:

\[
H_e(k)=A(k)\sin\chi(k)
\]

and, in the common weak-phase approximation,

\[
\chi(k)=\pi\Delta f\lambda k^2+\frac{\pi}{2}C_s\lambda^3k^4
\]

where `Delta f` is defocus, `lambda` is electron wavelength, `C_s` is spherical aberration, and `A(k)` is aperture/envelope damping.

Photon/electron dose can be modeled by binomial or Poisson event sampling:

\[
n_e\sim\mathcal P(D n_{\mathrm{mean}}),\qquad
\operatorname{SNR}\propto\sqrt{D}
\]

**How to simulate:** generate a specimen contrast image, apply dose-normalized electron counting or Poisson thinning, apply CTF and an envelope/MTF, add drift and detector noise, and crop or resample to pixel size. For dose-series data, retain one aligned, low-dose frame rather than forming an independent averaged target unless registration and damage are quantified.

**Real-data deviations:** electron arrival counts are not a free-standing Gaussian; detector DQE and MTF are instrument-specific; CTF varies with defocus, astigmatism, tilt, and thickness; beam damage changes the specimen during acquisition; drift and stage motion correlate across frames.

**Source:** N. Tanaka, 2017, “Contrast Transfer Function of a Transmission Electron Microscope,” DOI: https://doi.org/10.1007/978-4-431-56502-4_17 — **VERIFIED**. This source supports CTF terminology and phase contrast; a sample-specific dose/detector model still requires entry metadata.

**Status:** **SUPPORTED** for the displayed CTF and dose form at a high level; **PRELIMINARY** for specific dose and detector parameters.

## Motion blur

For an exposure accumulated over a camera trajectory:

\[
y=B x+n,\qquad
B x=\int_0^T w(t)\left(T_{d(t)}x\right)dt
\]

with `sum_t w(t)=1`. A common discrete approximation is:

\[
y=\sum_{k=1}^{K}w_k(x*h_k)+n
\]

where `h_k` is a shift or rotation kernel.

**How to simulate:** synthesize a sharp image sequence at a higher frame rate, apply image-space homographies or optical-flow displacements, average frames with the exposure weight, resize to target, and add sensor noise.

**Real-data deviations:** blur is nonlinear, scene-depth-dependent, rolling-shutter-dependent, and often coupled to sensor noise and saturation. Averaging clean reference frames only approximates true motion exposure.

**Status:** **SUPPORTED** for exposure models; **PRELIMINARY** for real shutter and depth detail.

## Defocus and optical blur

\[
y=h_\mathrm{defocus}*x+n
\]

A diffraction-limited circular aperture approximation is:

\[
H_{\mathrm{defocus}}(k)=\exp[-j\alpha W(k)]
\]

or, for incoherent imaging, the PSF is the squared Fourier transform of the pupil. In practice, use a measured kernel or depth-dependent PSF.

**How to simulate:** convolve a linear image with a disk, Gaussian approximation, Zernike pupil model, or measured depth-varying PSF; add signal-dependent noise and ISP.

**Real-data deviations:** depth, pupil aberrations, chromatic aberration, scatter, and ISP vary across the field; a spatially invariant Gaussian is usually only local.

**Status:** **SUPPORTED** for convolution; **PRELIMINARY** for parameter selection.

## Aliasing and super-resolution sampling

\[
y=D_k(H_{\mathrm{antialias}}x)+n
\]

For integer downsampling,

\[
y=D_k(H_{\mathrm{opt}}x),\qquad D_kz[m,n]=z[km,kn]
\]

**How to simulate:** generate continuous or high-resolution content, apply blur/filtering, rotate or translate subpixel, downsample, and add noise. If the target is sensor-realistic, use a camera-specific PSF and quantize after subsampling.

**Real-data deviations:** unknown kernel, CFA demosaicing, gain/ISO, edge halos, chromatic aberration, compression, and optical sampling vary; bicubic degradation is not the real transfer function.

**Status:** **SUPPORTED**; **PRELIMINARY** for kernel identification.

## JPEG compression

\[
y=C_\mathrm{JPEG}(x) + n_{\mathrm{codec}}
\]

JPEG operates by block DCT, quantization, and inverse DCT. `n_codec` is block-aligned, chroma-subsampled, and image-dependent rather than Gaussian.

**How to simulate:** encode the uncompressed image in Y/Cb/Cr or the benchmark's explicit color pipeline with a stated encoder, quality level, subsampling mode, and chroma scaling; decode to the target domain and round consistently.

**Real-data deviations:** software encoders differ, EXIF color transforms differ, re-encoding differs from first-generation coding, and 4:2:0 chroma subsampling affects RGB metrics.

**Status:** **SUPPORTED** for JPEG mechanics; **PRELIMINARY** for exact encoder implementation.

## Gaps and what was not checked

- Fitted SEM noise parameters and verified SEM denoising benchmarks were not found in this pass.
- TEM/STEM detector DQE/MTF and CTF calibration conventions are entry/instrument-specific and remain UNVERIFIED.
- No universal real fixed-pattern-noise model can be inferred without dark-field and flat-field camera captures.
- Concrete PSF/OTF measurements for FMD, CARE, BioSR, W2S, RealBlur, and instrument-specific SEM/TEM releases were not verified.
- Exact JPEG encoder behavior for legacy dataset derivatives should be rechecked from the archive/export scripts.
