# -*- coding: utf-8 -*-
"""
Created on Mon Oct 19 13:35:52 2026

@author: Lab-C019AQO
"""

import time 
import thorlabs_apt_device
from thorlabs_apt_device import BSC

from seabreeze.spectrometers import Spectrometer
import matplotlib.pyplot as plt
import numpy as np

spec = Spectrometer.from_first_available()
#ACQTIME=50
BG=1716505.5875
ACQTIME=float(input('Enter the acquisition time in ms'))
spec.integration_time_micros(ACQTIME*1000)  #Set integrationtime in microseconds
Wavelength=spec.wavelengths()[2:]  
np.savetxt('Wavelengths.txt', Wavelength)

TakeBG=input('Take Background? (y/n)')
if TakeBG=='y':
    input("Block Signal")
    BG=spec.intensities()[2:]
    BG=spec.intensities()[2:]
    input("Send Signal")
else:
    BG=spec.intensities()[2:]*0
I0=spec.intensities()[2:]  #Acquiredata
def PosENC2mm(x):
    return 2.44140625e-06*x
def Posmm2ENC(x):
    return int(4.09599998e+05*x)
#print(thorlabs_apt_device.devices.aptdevice.list_devices())
stage=BSC(serial_port="COM4",home=False,x=3)
X=0
Z=1
Y=2
NX=40
NY=40
StepSize=5000
IntegratedSignal=np.ones((NY,NX))*np.nan
Spectra=np.ones((NY,NX,len(Wavelength)))*np.nan
"""print(stage.status_[X][0]["moving_forward"])
stage.move_absolute(50000,bay=X,channel=0)
time.sleep(0.5)
print(stage.status_[X][0]["moving_forward"])
time.sleep(0.3)
print(stage.status_[X][0]["moving_forward"])
time.sleep(5)
print(stage.status_[X][0]["moving_forward"])"""
dX0=0
dY0=0
try:
    
    X0=stage.status_[X][0]["position"]

    Y0=stage.status_[Y][0]["position"]
    X0=Posmm2ENC(8)
    Y0=Posmm2ENC(8)
    time.sleep(3)
    print(PosENC2mm(X0),PosENC2mm(Y0))
    posx=0
    for j in range(NY):
        print(j)
        ytargert=j*StepSize+Y0
        stage.move_absolute(ytargert,bay=Y,channel=0)
        time.sleep(.3)
        stage.move_absolute(0,bay=X,channel=0)
        while stage.status_[X][0]["moving_reverse"]:
            print('not there yet')
            time.sleep(0.3)
        time.sleep(.3)    
        
        for i in range(NX):
            
            targetposX=i*StepSize+X0
            stage.move_absolute(targetposX,bay=X,channel=0)
            while np.abs(targetposX-posx)>5:
                time.sleep(0.05)
                posx=stage.status_[X][0]["position"]
            #while stage.status_[X][0]["moving_forward"]:
                #print('not there yet')
                #time.sleep(0.1)
            #time.sleep(0.1)
            #finalpos=stage.status_[X][0]["position"]
            #finalposy=stage.status_[Y][0]["position"]
            I0=spec.intensities()[2:]-BG  #Acquiredata
            IntegratedSignal[j,i]=np.sum(I0)
            Spectra[j,i,:]=I0
            #plt.plot(Wavelength,I0)
            #plt.pause(0.05)
            #print(PosENC2mm(finalpos),PosENC2mm(finalposy))
        if (j%5==0)*(j>0):
            plt.imshow(IntegratedSignal)
            plt.colorbar()
            plt.pause(0.05)
            np.savetxt('InetgratedSignal.txt', IntegratedSignal)
            np.save('SpectralMap.npj',Spectra)
        elif j==0:
            plt.figure()
            plt.plot(Wavelength,I0)
            plt.pause(0.05)
            plt.figure()
        
finally:
    stage.move_absolute(X0,bay=X,channel=0)
    stage.move_absolute(Y0,bay=Y,channel=0)
    #stage.move_absolute(0,bay=Y,channel=0)
    time.sleep(5)
    finalpos=stage.status_[X][0]["position"]
    finalposy=stage.status_[Y][0]["position"]
    print(finalpos,finalposy)
    stage.close()
    spec.close()
    plt.imshow(IntegratedSignal)
    plt.colorbar()
    np.savetxt('InetgratedSignal.txt', IntegratedSignal)
    np.save('SpectralMap',Spectra)