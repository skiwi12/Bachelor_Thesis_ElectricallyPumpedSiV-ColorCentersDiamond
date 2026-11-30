import numpy as np
import matplotlib.pyplot as plt

wavelengths_SiV = np.load('data/Wavelengths_SiV.npy')
spectral_map_SiV = np.load('data/SpectralMap_SiV.npy')

# Number of plots per row and column
nx = 5
ny = 5

fig, axes = plt.subplots(ny, nx, figsize=(10, 10))

for i in range(ny):
    for j in range(nx):
        ax = axes[i, j]
        ax.plot(wavelengths_SiV, spectral_map_SiV[i * nx + j][0], label=f"Position ({0}, {i})")
        ax.set_title(f"Position ({i}, {j})")
        ax.set_xlabel("Wavelength (nm)")
        ax.set_ylabel("Intensity (a.u.)")
        ax.legend()

plt.tight_layout()
plt.show()