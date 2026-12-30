import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

fig, ax = plt.subplots()
ln, = ax.plot([], [], '-', color='r', lw=1)
time_template = 'LOVE = %.1fs'
time_text = ax.text(0.05, 0.9, '', transform=ax.transAxes)


def init():
    ax.set_xlim(-3, 3)
    ax.set_ylim(-2, 3)
    return ln,


def heart_y(xi, ii):
    yi = (xi ** (2/3)) + (0.9 * (3.3 - xi ** 2) ** 0.5) * np.cos(ii * np.pi * xi)
    # at the far edge the square root becomes complex, so take its size
    if np.iscomplexobj(yi):
        yi = np.around(abs(yi), decimals=4)
    return np.around(yi, decimals=3)


def update(ii):
    xdata, ydata = [], []

    # left half
    for i in range(0, 183):
        xi = (182 - i) / 100
        xdata.append(0.01 * i - 1.82)
        ydata.append(heart_y(xi, ii))

    # right half
    for i in range(0, 182):
        xi = i / 100
        xdata.append(xi)
        ydata.append(heart_y(xi, ii))

    ln.set_data(xdata, ydata)
    time_text.set_text(time_template % ii)
    return ln, time_text


ani = FuncAnimation(fig, update, np.linspace(0, 13.14, 100),
                    init_func=init, interval=100)
ani.save('love.gif', writer='pillow', fps=60)
plt.show()
