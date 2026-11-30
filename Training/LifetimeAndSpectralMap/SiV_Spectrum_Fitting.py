import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit, OptimizeWarning

spectral_map_500steps = np.load('data/SpectralMap_5000StepSize.npy')
wavelengths = np.loadtxt('data/Wavelengths.txt')

def fit_pixel(y):
    y = np.asarray(y, dtype=float)              # avoids uint16 wrap-around
    if not np.all(np.isfinite(y)):
        return FAILED

    # Background guess from both edges (median → robust against noise)
    n = max(3, len(y) // 10)
    xl, yl = wavelengths_SiV[:n].mean(),  np.median(y[:n])
    xr, yr = wavelengths_SiV[-n:].mean(), np.median(y[-n:])
    m0 = (yr - yl) / (xr - xl)
    c0 = yl + m0 * (xm - xl)

    # Peak guess: highest point above background near the ZPL
    y_corr = y - (m0 * (wavelengths_SiV - xm) + c0)
    near = np.abs(wavelengths_SiV - ZPL_SiV_lambda) <= X0_WINDOW
    k = np.argmax(np.where(near, y_corr, -np.inf))
    x00 = wavelengths_SiV[k]
    gamma0 = 0.5
    A0 = max(y_corr[k], 1e-6) * np.pi * gamma0  # area from height = A/(π·γ)

    p0 = np.clip([A0, x00, gamma0, m0, c0], lb, ub)

    # Fit; treat all fit errors and "covariance not estimable" as failure
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("error", OptimizeWarning)
            popt, pcov = curve_fit(lorentz_peak, wavelengths_SiV, y,
                                   p0=p0, bounds=(lb, ub), maxfev=10000)
    except (RuntimeError, ValueError, OptimizeWarning):
        return FAILED

    # Quality checks: reject fits that converged but aren't a real peak
    A, x_0, gamma, m, c = popt
    if not np.all(np.isfinite(np.diag(pcov))):
        return FAILED
    if np.isclose(gamma, GAMMA_MIN, rtol=0.01) or np.isclose(gamma, GAMMA_MAX, rtol=0.01):
        return FAILED                            # width stuck at a bound
    noise = np.std(y - lorentz_peak(wavelengths_SiV, *popt))
    if A / (np.pi * gamma) < MIN_SNR * noise:
        return FAILED                            # peak not above noise
    return popt