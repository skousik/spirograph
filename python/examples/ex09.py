import numpy as np

from spirograph import spirograph
from spirograph.plotting import animate_family, rainbow, run


def make():
    curves = []
    for W in range(1, 501, 3):
        cap = W % 3
        a = np.deg2rad(W)
        p = spirograph(l=[abs(np.sin(a)), np.cos(a)], w=[1, cap % W + 1], N=3000)
        curves.append((p, rainbow(W)))
    return animate_family(curves, size=1.5)


if __name__ == "__main__":
    run(make)
