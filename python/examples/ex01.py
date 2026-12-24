from spirograph import spirograph
from spirograph.plotting import animate_arm, run


def make():
    p = spirograph(l=[5, 3, 1], w=[1, -2, 4], N=100)
    return animate_arm(p, size=10, interval=30)


if __name__ == "__main__":
    run(make)
