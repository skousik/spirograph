from spirograph import spirograph
from spirograph.plotting import animate_arm, run


def make():
    l = [15, 10, 5, 1]
    p = spirograph(l, w=[1, -2, 4, -8], N=300)
    return animate_arm(p, size=sum(l), linewidth=0.5)


if __name__ == "__main__":
    run(make)
