from pathlib import Path

import numpy as np
from matplotlib import pyplot as plt
from numpy import array, loadtxt
from scipy.sparse import find

# Example: Motion of a Falling Tennis Ball

## Calculating displacement with physical model
g = 9.81
t = array([0.0, 0.1, 0.2, 0.3, 0.4, 0.5])
# y(t) = y_0 - 1/2 * g * t^2
y = 1.6 - 0.5 * g * t**2
print(y)

## Calculating velocity with physical model
# v = dy/dt
# => v = d/dt (y_0 - 1/2 * g * t^2) = -g * t
#
# a = dv/dt
# => a = -g = -9.81 m/s

## high resolution data
data_file = Path(__file__).parent / "fallingtennisball02.d"
t,x = loadtxt(data_file, usecols=(0, 1), unpack=True)

# calculate velocity
n = len(x)
dt = t[1] - t[0]
v = np.zeros(n - 1, float)
for i in range(n - 1):
    v[i] = (x[i + 1] - x[i])/dt

# calculate acceleration
a = np.zeros(n - 1, float)
for i in range(1, n - 1):
    a[i] = (v[i] - v[i-1])/dt

# plotting
plt.subplot(3, 1, 1)
plt.plot(t, x)
plt.ylabel('x (m)')

plt.subplot(3, 1, 2)
plt.plot(t[0:n-1], v)
plt.ylabel('v (m/s)')

plt.subplot(3, 1, 3)
plt.plot(t[1:n-1], a[1:n-1])
plt.ylabel('a (m/s^2)')

plt.xlabel('t (s)')
plt.show()

# plotting parts of data (enlarged)
imax = np.argmax(t[np.where(t <= 0.5)])
plt.plot(t[1:imax],a[1:imax])
plt.xlabel('t [s]')
plt.ylabel('a [m/sˆ2]')
plt.show()


# Model vs. experimental data
g = 9.81  # m/s^2
y0 = 1.6  # m
vt = -g*t
yt = y0 - 0.5*g*t**2
plt.subplot(2, 1, 1)
plt.plot(t[0:imax], x[0:imax], '-r')
plt.plot(t[0:imax], yt[0:imax], '--b')
plt.xlabel('t [s]')
plt.ylabel('y [m]')
plt.subplot(2, 1, 2)
plt.plot(t[0:imax], v[0:imax], '-r')
plt.plot(t[0:imax], vt[0:imax], '--b')
plt.xlabel('t [s]')
plt.ylabel('v [m/s]')
plt.show()