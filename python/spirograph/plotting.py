"""Animations shared by the examples."""

import argparse

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation


def black_axes(size=None):
    """A square figure with black axes, spanning [-size, size] if size is given."""
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.set_facecolor("black")
    ax.set_aspect("equal")
    if size is not None:
        ax.set(xlim=(-size, size), ylim=(-size, size))
    return fig, ax


def animate_arm(p, size, trace=(-1,), color="white", leg_color=(0.3, 0.3, 0.3),
                linewidth=1.5, hide_legs_at_end=False, interval=10):
    """Animate the arm moving while the ends of some of its links leave a trace.

    p: output of spirograph or spirograph2.
    trace: indices of the links whose ends leave a trace.
    color: trace color, or a function from frame number (from 0) to color.
    """
    x, y = p[0::2], p[1::2]
    N = p.shape[1]
    fig, ax = black_axes(size)
    (legs,) = ax.plot([], [], color=leg_color, linewidth=linewidth)
    traces = [ax.plot([], [], linewidth=linewidth)[0] for _ in trace]

    def update(k):
        legs.set_data(np.r_[0, x[:, k]], np.r_[0, y[:, k]])
        legs.set_visible(not (hide_legs_at_end and k == N - 1))
        for line, i in zip(traces, trace):
            line.set_data(x[i, : k + 1], y[i, : k + 1])
            line.set_color(color(k) if callable(color) else color)
        return legs, *traces

    return FuncAnimation(fig, update, frames=N, interval=interval, blit=True, repeat=False)


def animate_family(curves, size=None, shown=lambda k: slice(None), step=1, interval=30):
    """Draw a family of spirographs on top of each other.

    curves: list of (p, color), with p the output of spirograph.
    shown: function from frame number k to the slice of the lines drawn so far
        that are visible in that frame. By default, all of them are.
    step: number of spirographs to add per frame (more is faster for big families).
    """
    fig, ax = black_axes(size)
    lines = [
        ax.plot(x, y, color=color, linewidth=0.5)[0]
        for p, color in curves
        for x, y in zip(p[0::2], p[1::2])
    ]
    per_frame = step * len(lines) // len(curves)
    frames = -(-len(curves) // step)  # round up

    def update(k):
        for line in lines:
            line.set_visible(False)
        for line in lines[: per_frame * (k + 1)][shown(k)]:
            line.set_visible(True)
        return lines

    return FuncAnimation(fig, update, frames=frames, interval=interval, blit=True, repeat=False)


def rainbow(W):
    """Color that cycles with W (in radians)."""
    return tuple(140 * abs(np.sin(W + k * 2 * np.pi / 3)) / 141 for k in range(3))


def run(make):
    """Show the animation returned by make(), or save it if --save is passed."""
    parser = argparse.ArgumentParser()
    parser.add_argument("--save", metavar="FILE",
                        help="save to FILE instead of opening a window: .gif for the "
                        "animation, .png/.pdf/.svg for the final frame")
    args = parser.parse_args()
    if args.save:
        plt.switch_backend("agg")
    anim = make()
    if not args.save:
        plt.show()
    elif args.save.lower().endswith(".gif"):
        anim.save(args.save, writer="pillow")
    else:
        save_last_frame(anim, args.save)


def last_frame(anim):
    """Put the figure of an animation in its final state and return it."""
    anim._draw_was_started = True  # we draw it ourselves, so silence the unused-animation warning
    anim._func(anim._save_count - 1)
    return anim._fig


def save_last_frame(anim, path):
    last_frame(anim).savefig(path, dpi=200)
