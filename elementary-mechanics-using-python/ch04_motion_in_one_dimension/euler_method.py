from pathlib import Path

import numpy as np
from matplotlib import pyplot as plt
from numpy import loadtxt

data_file = Path(__file__).parent / "therocket.dat"
t,a = loadtxt(data_file, usecols=(0, 1), unpack=True)

dt = t[1] - t[0]
n = len(t)
x = np.zeros(n)
v = np.zeros(n)
x[0] = 0.0  # initial value
v[0] = 0.0  # initial value
for i in range(1, n):
    v[i] = v[i-1] + a[i-1] * dt
    x[i] = x[i-1] + v[i-1] * dt


plt.subplot(3, 1, 1)
plt.plot(t, x, '--b')
plt.xlabel('t [s]')
plt.ylabel('x [m]')
plt.subplot(3, 1, 2)
plt.plot(t, v, '-r')
plt.xlabel('t [s]')
plt.ylabel('v [m/s]')
plt.subplot(3, 1, 3)
plt.plot(t, a, '+g')
plt.xlabel('t [s]')
plt.ylabel('a [m/s^2]')

plt.show()
