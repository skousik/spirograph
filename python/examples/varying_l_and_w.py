import numpy as np

from spirograph import spirograph2
from spirograph.plotting import animate_arm, run


def make():
    T, N = 2 * np.pi, 200
    t = np.linspace(0, T, N)
    lmax = np.array([5, 3, 1])
    l = lmax[:, None] * [np.sin(t), np.cos(t), np.sin(t + np.pi)]
    p = spirograph2(l, w=[1, -2, 7], T=T, N=N)
    return animate_arm(p, size=1.2 * sum(lmax), interval=30)


if __name__ == "__main__":
    run(make)
