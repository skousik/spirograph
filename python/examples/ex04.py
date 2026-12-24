import numpy as np

from spirograph import spirograph
from spirograph.plotting import animate_arm, run


def color(k):
    """Slowly varying color; try changing the rate or the phases."""
    phases = np.array([0, 5 * np.pi / 6, 6 * np.pi / 7])
    return (1 + np.sin((k + 1) / 13 + phases)) / 2


def make():
    l = [10, 8, 6]
    p = spirograph(l, w=[1, -11, 21], N=500)
    return animate_arm(p, size=1.1 * sum(l), trace=[1, 2], color=color,
                       leg_color=(0.6, 0.5, 0.4), linewidth=1, hide_legs_at_end=True)


if __name__ == "__main__":
    run(make)
