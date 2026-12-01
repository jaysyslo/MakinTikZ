"""Test wide-form seaborn scatterplot TikZ output does not scale quadratically."""

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
from matplotlib.figure import Figure

import makintikz

from .helpers import assert_equality

mpl.use("Agg")

_TEST_N = 5


def _build_wide_scatterplot(n: int, seed: int = 42) -> Figure:
    rng = np.random.default_rng(seed)
    data = rng.random((4, n))
    fig, ax = plt.subplots()
    sns.scatterplot({str(i): d for i, d in enumerate(data)}, ax=ax)
    return fig


def plot() -> Figure:
    """Representative figure for reference TikZ equality testing."""
    return _build_wide_scatterplot(_TEST_N, seed=42)


def test() -> None:
    assert_equality(plot, __file__[:-3] + "_reference.tex")

    # Verify linear-ish scaling rather than quadratic blowup across n
    small_fig = _build_wide_scatterplot(5, seed=42)
    large_fig = _build_wide_scatterplot(64, seed=42)
    try:
        small_len = len(makintikz.get_tikz_code(small_fig))
        large_len = len(makintikz.get_tikz_code(large_fig))
    finally:
        plt.close(small_fig)
        plt.close(large_fig)

    # For 4 series x n points, output size grows roughly linearly with n (64 / 5 = 12.8x),
    # not quadratically ((64 / 5)**2 ≈ 163.8x).
    assert large_len < small_len * 25
