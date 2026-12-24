from spirograph import fibonacci, spirograph
from spirograph.plotting import animate_arm, run


def make():
    w = fibonacci(5, 2)
    l = w[::-1]
    p = spirograph(l, w, N=500)
    return animate_arm(p, size=1.1 * sum(l), trace=range(len(l)), leg_color=(0.6, 0.5, 0.4), linewidth=1)


if __name__ == "__main__":
    run(make)
