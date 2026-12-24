import numpy as np

from spirograph import spirograph
from spirograph.plotting import animate_family, run


def color(W):
    return tuple(abs(np.sin(W + k * 2 * np.pi / 3)) / 1.01 for k in range(3))


def make():
    cap = 7
    curves = []
    for W in range(1, 1001, 3):
        a = np.deg2rad(W)
        p = spirograph(l=[abs(np.sin(a)), np.sin(a)], w=[1, cap % W + 1], f=[np.pi / 2] * 2, N=3000)
        curves.append((p, color(W)))
    return animate_family(curves, size=1.5, step=4, interval=80)


if __name__ == "__main__":
    run(make)
