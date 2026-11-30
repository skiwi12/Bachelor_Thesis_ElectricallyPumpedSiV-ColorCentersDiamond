import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

from FitModels import lorentz_peak

ZPL_SiV_lambda = 738.0 # nm
scan_range = 20.0 # nm

spectral_map_500steps = np.load('data/SpectralMap_5000StepSize.npy')
wavelengths = np.loadtxt('data/Wavelengths.txt')

SiV_mask = (wavelengths >= ZPL_SiV_lambda - scan_range) & (wavelengths <= ZPL_SiV_lambda + scan_range)
wavelengths_SiV = wavelengths[SiV_mask]
spectral_map_SiV = spectral_map_500steps[:, :, SiV_mask]

rows = len(spectral_map_SiV)
cols = len(spectral_map_SiV[0])
SiV_heatmap = np.zeros((rows, cols))

for i, y_specs in enumerate(spectral_map_SiV):
    for j, x_specs in enumerate(y_specs):

        A0      = 150
        x0 = ZPL_SiV_lambda
        gamma0 = 0.5
        m = (x_specs[-1] - x_specs[0]) / (wavelengths_SiV[-1] - wavelengths_SiV[0])
        c = x_specs[0] - m * wavelengths_SiV[0]
        p0 = [A0, x0, gamma0, m, c]
        bounds = ([0, wavelengths_SiV.min(), 0, -np.inf, -np.inf],
                  [np.inf, wavelengths_SiV.max(), np.inf, np.inf, np.inf])

        try:
            popt, pcov = curve_fit(lorentz_peak, wavelengths_SiV, x_specs,
                           p0=p0, bounds=bounds, maxfev=10)
        except RuntimeError:
            popt = np.full(5, np.nan)      # mark failed fit instead of crashing
            print(f"Fit failed at position ({i}, {j})")

        SiV_heatmap[i, j] = lorentz_peak(popt[1], *popt)

rows = len(spectral_map_500steps)
cols = len(spectral_map_500steps[0])
integral_heatmap = np.zeros((rows, cols))
for i, y_specs in enumerate(spectral_map_500steps):
    for j, x_specs in enumerate(y_specs):
        integrated = np.sum(x_specs)
        integral_heatmap[i][j] = integrated

np.save('data/SiV_heatmap.npy', SiV_heatmap)
np.save('data/Integral_heatmap.npy', integral_heatmap)

np.save('data/Wavelengths_SiV.npy', wavelengths_SiV)
np.save('data/SpectralMap_SiV.npy', spectral_map_SiV)