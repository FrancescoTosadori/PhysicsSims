import matplotlib.pyplot as plt
import numpy as np


class Emitter:
    def __init__(self, _x, _y, _amp, _lamda, _phi):
        self.x = _x
        self.y = _y
        self.amp = _amp
        self.lamda = _lamda
        self.phi = _phi
        self.k = 2 * np.pi / self.lamda

    def intensity(self, _x, _y):
        dx = self.x - _x
        dy = self.y - _y
        r = np.sqrt(dx**2 + dy**2)
        return self.amp * np.sin(self.k * r + self.phi)


class Meshgrid:
    def __init__(self, width, scale, x_offset, y_offset):
        self.width = width
        self.scale = scale
        self.x_offset = x_offset
        self.y_offset = y_offset
        self.x = np.linspace(- self.width + self.x_offset, self.width + self.x_offset, self.scale)
        self.y = np.linspace(- self.width + self.y_offset, self.width + self.y_offset, self.scale)
        self.X, self.Y = np.meshgrid(self.x,self.y)




lamda_red_light = 650 * 10**(-9)

i = 1
while i <= 40:
    X_emitters = np.linspace(-lamda_red_light * 15, lamda_red_light * 15, i)


    emitters = [Emitter(x, 0, 1, lamda_red_light, 0) for x in X_emitters]


    width = 2*10**(-4)
    scale = 250
    x_offset = 0
    y_offset = 0

    screen = Meshgrid(width, scale, x_offset, y_offset)

    Z = 0
    for emitter in emitters:
        Z += emitter.intensity(screen.X, screen.Y)

    Z = Z**2


    plt.imshow(Z, extent=[screen.x.min(), screen.x.max(), screen.y.min(), screen.y.max()], origin='lower', cmap='inferno')
    #plt.show()
    plt.savefig("%s.jpg"%(i))
    i += 1

