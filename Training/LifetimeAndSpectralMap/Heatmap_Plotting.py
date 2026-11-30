import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import SymLogNorm

SiV_heatmap = np.load('data/SiV_heatmap.npy')
integral_heatmap = np.load('data/Integral_heatmap.npy')


# Calculate fitted curve points for plotting
# x = np.linspace(min(wavelengths_SiV), max(wavelengths_SiV), 1000)
# y = lorentz_peak(x, popt[0], popt[1], popt[2], popt[3], popt[4])
# plt.plot(wavelengths_SiV, spectral_map_SiV[0][0])
# plt.plot(x, y, color="red", label="Fitting curve")

rows, cols = SiV_heatmap.shape
extent = [0, cols, 0, rows]

plt.imshow(SiV_heatmap, origin="lower", cmap="inferno", aspect="auto",
           extent=extent)
plt.colorbar(label="SiV intensity")

plt.imshow(integral_heatmap, origin="lower", cmap="gray", aspect="auto", alpha=0.5,
           extent=extent)
plt.colorbar(label="integrated intensity")

plt.title('Heat Map of SiV activity')
plt.xlabel('Wavelength (nm)')
plt.ylabel('Intensity (a.u.)')
plt.show()