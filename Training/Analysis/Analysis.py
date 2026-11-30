import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from scipy.optimize import curve_fit

from FitModels import lorentz_peak

df_1 = pd.read_csv("Sample G 1.txt", delimiter="\t")
df_1 = df_1.dropna(axis=1, how="all")
df_1.columns = ["x", "y"]

# Filter high negative values out
threshold_upper_y = 1000
threshold_lower_y = -100
df_1 = df_1[threshold_lower_y < df_1["y"]]

# Plot full data
x_1 = df_1["x"]
y_1 = df_1["y"]
plt.plot(x_1, y_1, color="blue", label="Full data")

# Plot only subset of data
sub = df_1[(df_1["x"] >= 560) & (df_1["x"] <= 570)]
x_1_sub = sub["x"]
y_1_sub = sub["y"]




A0 = max(y_1_sub)
x0 = sub[sub["y"] == sub["y"].max()]["x"].to_list()
gamma0 = 1.0
p0 = [A0, x0[0], gamma0, 10, 0]


popt, pcov = curve_fit(lorentz_peak, x_1_sub, y_1_sub, 
                       p0=p0,
                       bounds=([0, x_1_sub.min(), 0, -np.inf, -np.inf],
                               [np.inf, x_1_sub.max(), np.inf, np.inf, np.inf]))
print(popt)

# Calculate fitted curve points for plotting
x = np.linspace(min(x_1_sub), max(x_1_sub), 1000)
y = lorentz_peak(x, popt[0], popt[1], popt[2], popt[3], popt[4])

# Create line at location x0
line_x0 = [[popt[1], popt[1]], [min(y), max(y)]]


plt.plot(x_1_sub, y_1_sub, color="red", label="Data subset")
plt.plot(x, y, color="Green", label="Fitting curve")
plt.plot(line_x0[0], line_x0[1], linestyle="dashed", label=f"Location paramter x0={popt[1]:.1f}")

plt.title("Measured emission spectrum of a diamond probe (550nm - 570nm)")
plt.legend()
plt.show()