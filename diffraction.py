import matplotlib.pyplot as plt 
import numpy as np

width = 5*10**(-5)
resolution = 4000

x = np.linspace(-width, width, resolution)
y = np.linspace(-width, width, resolution)

lamda_1 = 650 * 10**(-9)
lamda_2 = 650 * 10**(-9)

distance = lamda_1 * 30

emitter_1 = [-distance/2, 0]
emitter_2 = [ distance/2, 0]

k_1 = 2 * np.pi / lamda_1
k_2 = 2 * np.pi / lamda_2

A_1 = 1
A_2 = 1

phi_1 = 0
phi_2 = 0

X, Y = np.meshgrid(x,y)

r_1 = r_1 = np.sqrt((X - emitter_1[0])**2 + (Y - emitter_1[1])**2)
r_2 = np.sqrt((X - emitter_2[0])**2 + (Y - emitter_2[1])**2)

Z = A_1 * np.sin(k_1 * r_1 + phi_1) + A_2 * np.sin(k_2 * r_2 + phi_2)

plt.imshow(Z, extent=[x.min(), x.max(), y.min(), y.max()], origin='lower', cmap='inferno')
plt.colorbar()
plt.show()