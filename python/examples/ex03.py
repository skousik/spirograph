from spirograph import spirograph
from spirograph.plotting import animate_arm, run


def make():
    l = [15, 7, 3, 1]
    p = spirograph(l, w=[1, -2, 4, -8], N=300)
    return animate_arm(p, size=1.1 * sum(l), trace=[1, 3], leg_color=(0.6, 0.5, 0.4), linewidth=1)


if __name__ == "__main__":
    run(make)
