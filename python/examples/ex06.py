import numpy as np

from spirograph import spirograph
from spirograph.plotting import animate_family, rainbow, run


def make():
    cap = 75
    curves = []
    for W in range(1, 76, 3):
        a = np.deg2rad(W)
        p = spirograph(l=[np.sin(a), np.cos(a) / 10], w=[1, W % cap], N=3000)
        curves.append((p, rainbow(W)))
    return animate_family(curves, interval=60)


if __name__ == "__main__":
    run(make)
