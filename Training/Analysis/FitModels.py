import pandas as pd
import numpy as np
from scipy.optimize import curve_fit

'''
This function represents the Cauchy peak
x:  
A: peak of the curve
x_0: location parameter (peak location)
gamma: scale parameter (HWHM)
m: tilt of the function
c:
'''
def lorentz_peak(x, A, x_0, gamma, m, c):
    return (A/np.pi * gamma/( (x - x_0)**2 + gamma**2 ) + m*x + c)


'''
This function represent the Gaussian peak
x:
A: peak of the curve
x_0: Location paramter (peak location)
sigma: width paramter (HWHM)
'''
def gaussian_peak(x, A, x_0, sigma, m, c):
    return (A/(np.sqrt(2*np.pi) * sigma) * np.exp(-(x - x_0)**2/(2*sigma**2)) + m*x + c)



'''
Exponential decay model
'''
def ExpDecay(t, tau, A, c):
    return A * np.exp(-t/tau) + c


'''
Double exponential decay model

'''
def DExpDec(t):
    pass
