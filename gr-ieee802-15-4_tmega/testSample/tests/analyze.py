import numpy as np
fs = 4e6
x = np.fromfile('Iris.cf32', dtype=np.complex64, count=int(10*fs))
x = x[int(0.1*fs):]
w = int(fs*1e-3)
p = (np.abs(x[:len(x)//w*w])**2).reshape(-1, w).mean(1)
print("peak:", np.abs(x).max(), " clipped samples %:", 100*np.mean(np.abs(x.real)>0.99))
print("power dB  min/median/max:", 10*np.log10(p.min()), 10*np.log10(np.median(p)), 10*np.log10(p.max()))
print("first 40 ms (dB):", np.round(10*np.log10(p[:40]),1))
f = np.fft.fftshift(np.fft.fft(x[:1<<16]*np.hanning(1<<16)))
fr = np.fft.fftshift(np.fft.fftfreq(1<<16, 1/fs))
P = 20*np.log10(np.abs(f)+1e-12)
print("strongest freq (kHz):", fr[np.argmax(P)]/1e3)