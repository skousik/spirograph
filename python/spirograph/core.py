"""Planar forward kinematics of a chain of links spinning at constant rates."""

import numpy as np


def spirograph(l, w, f=None, T=2 * np.pi, N=500):
    """Positions of the ends of the links of a planar arm over time.

    l, w, f: length, angular velocity, and phase of each link (n values each).
    T, N: final time and number of time steps.

    Returns a (2n, N) array, laid out as in the MATLAB version: rows 2i and
    2i+1 (counting from 0) are the x and y positions of the end of link i.
    """
    l, w = np.ravel(l), np.ravel(w)
    f = np.zeros(len(l)) if f is None else np.ravel(f)
    if not len(l) == len(w) == len(f):
        raise ValueError("Must have the same number of links, angular velocities, and phases!")
    t = np.linspace(0, T, N)
    return _chain(l[:, None], w[:, None] * t + f[:, None])


def spirograph2(l, w, T=2 * np.pi, N=500):
    """Like spirograph, but l and w can vary over time.

    l and w are each either n values (constant) or an (n, N) array.
    """
    l, w = (a[:, None] if a.ndim == 1 else a for a in (np.asarray(l), np.asarray(w)))
    if len(l) != len(w):
        raise ValueError("Must have the same number of links and angular velocities!")
    return _chain(l, w * np.linspace(0, T, N))


def _chain(l, angle):
    """Sum the link vectors along the chain, given (n, N) absolute link angles."""
    p = np.empty((2 * angle.shape[0], angle.shape[1]))
    p[0::2] = np.cumsum(l * np.cos(angle), axis=0)
    p[1::2] = np.cumsum(l * np.sin(angle), axis=0)
    return p


def fibonacci(n, m=1):
    """The m-th through n-th Fibonacci numbers, counting from 1."""
    f = [1, 1]
    while len(f) < n:
        f.append(f[-1] + f[-2])
    return np.array(f[m - 1 : n])
