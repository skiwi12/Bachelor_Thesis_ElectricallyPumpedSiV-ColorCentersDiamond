import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

class Spectrum:
    def __init__(self, wavelengths_x, counts_y):
        self.wavelengths = wavelengths_x
        pass

    def guess_p0(self, x, y):
        pass

    def fit_spectrum(self, wavelengths_x, counts_y, model, scan_range):
        pass

    def create_heatmap(self, spectral_map, model):
        rows = len(spectral_map)
        cols = len(spectral_map[0])

        for j, y_specs in enumerate(spectral_map):
            for i, x_specs in enumerate(y_specs):
                #p0 = guess_p0(self.wavelengths, x_specs)

                p0 = 0
                bounds = 0

                try:
                    popt, pcov = curve_fit(model, 
                                           self.wavelengths, 
                                           x_specs, 
                                           p0=p0, 
                                           bounds=bounds, 
                                           maxfev=10)
                except:
                    pass


    def get_fit_paramters(self):
        pass

    def get_fit_parameter_errors(self):
        pass

