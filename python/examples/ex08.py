import numpy as np

from spirograph import spirograph
from spirograph.plotting import animate_family, rainbow, run

Ws = range(1, 501, 3)


def shown(k):
    # Start over whenever W is a multiple of 7, and let the curves build up in between.
    # (In the MATLAB version, clf also turns "hold" off, so after the first clear only
    # the latest curve is ever visible.)
    start = max((j for j in range(k + 1) if Ws[j] % 7 == 0), default=0)
    return slice(2 * start, None)  # two curves per W, one for each link


def make():
    cap = 4
    curves = []
    for W in Ws:
        a = np.deg2rad(W)
        p = spirograph(l=[abs(np.sin(a)), np.cos(a)], w=[1, cap % W + 1], N=3000)
        curves.append((p, rainbow(W)))
    return animate_family(curves, shown=shown)


if __name__ == "__main__":
    run(make)
