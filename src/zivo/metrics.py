"""Evaluation metrics on 2-D float arrays in normalised units. data_range is explicit."""
import numpy as np
from skimage.metrics import peak_signal_noise_ratio, structural_similarity


def psnr(pred, gt, data_range):
    return float(peak_signal_noise_ratio(gt, pred, data_range=data_range))


def ssim(pred, gt, data_range):
    return float(structural_similarity(gt, pred, data_range=data_range))


def frc_curve(a, b):
    """Fourier ring correlation between two same-size square images, rings of 1 px width."""
    fa, fb = np.fft.fftshift(np.fft.fft2(a)), np.fft.fftshift(np.fft.fft2(b))
    n = a.shape[0]
    y, x = np.indices(a.shape)
    r = np.hypot(y - n // 2, x - n // 2).astype(int)
    nr = n // 2
    num = np.bincount(r.ravel(), (fa * np.conj(fb)).real.ravel(), minlength=nr)[:nr]
    da = np.bincount(r.ravel(), (np.abs(fa) ** 2).ravel(), minlength=nr)[:nr]
    db = np.bincount(r.ravel(), (np.abs(fb) ** 2).ravel(), minlength=nr)[:nr]
    return num / np.sqrt(da * db + 1e-12)


def frc_mean(pred, gt):
    """Mean FRC over rings 1..N/2-1 (DC ring excluded): 1 = identical spectra."""
    return float(frc_curve(pred, gt)[1:].mean())


def all_metrics(pred, gt, data_range):
    return {'psnr': psnr(pred, gt, data_range), 'ssim': ssim(pred, gt, data_range),
            'frc': frc_mean(pred, gt)}
