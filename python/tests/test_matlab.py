"""Compare link paths with those computed by the MATLAB code (matlab_paths.npz)."""

from pathlib import Path

import numpy as np
import pytest

from spirograph import fibonacci, spirograph, spirograph2

GOLD = np.load(Path(__file__).parent / "matlab_paths.npz")
F = fibonacci(5, 2)
S, C = np.sin(np.deg2rad(148)), np.cos(np.deg2rad(148))  # last curve of ex10

CASES = {
    "ex01": dict(l=[5, 3, 1], w=[1, -2, 4], N=100),
    "ex02": dict(l=[15, 10, 5, 1], w=[1, -2, 4, -8], N=300),
    "ex03": dict(l=[15, 7, 3, 1], w=[1, -2, 4, -8], N=300),
    "ex04": dict(l=[10, 8, 6], w=[1, -11, 21], N=500),
    "ex05": dict(l=F[::-1], w=F, N=500),
    "ex10": dict(l=[S, C], w=[1, 8], N=3000),
}


@pytest.mark.parametrize("name", CASES)
def test_spirograph(name):
    np.testing.assert_allclose(spirograph(**CASES[name]), GOLD[name], atol=1e-11)


def test_spirograph2():
    t = np.linspace(0, 2 * np.pi, 200)
    l = np.array([[5], [3], [1]]) * [np.sin(t), np.cos(t), np.sin(t + np.pi)]
    p = spirograph2(l, [1, -2, 7], N=200)
    np.testing.assert_allclose(p, GOLD["testing_varying_l_and_w"], atol=1e-11)


def test_spirograph2_with_constants_matches_spirograph():
    np.testing.assert_allclose(spirograph2([5, 3], [1, -2]), spirograph([5, 3], [1, -2]))


def test_phase():
    # a quarter turn of phase in every link rotates the whole drawing
    p, q = spirograph([5, 3], [1, -2]), spirograph([5, 3], [1, -2], [np.pi / 2] * 2)
    np.testing.assert_allclose(q[0::2], -p[1::2], atol=1e-12)
    np.testing.assert_allclose(q[1::2], p[0::2], atol=1e-12)


def test_mismatched_lengths():
    with pytest.raises(ValueError):
        spirograph([1, 2], [1])
    with pytest.raises(ValueError):
        spirograph2([1, 2], [1])


def test_fibonacci():
    assert fibonacci(5, 2).tolist() == [1, 2, 3, 5]
    assert fibonacci(1).tolist() == [1]
