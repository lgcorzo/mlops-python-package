"""Unit tests for swarm_metrics."""

import pytest

from regression_model_template.utils.swarm_metrics import (
    compute_latency_stats,
    compute_median,
)


def test_compute_latency_stats_basic() -> None:
    """Verify min, max, mean, and p95 on a 20-element sample."""
    samples = [float(i) for i in range(1, 21)]
    stats = compute_latency_stats(samples)
    assert stats["min"] == 1.0
    assert stats["max"] == 20.0
    assert stats["mean"] == pytest.approx(10.5)
    assert stats["p95"] == 19.0


def test_compute_latency_stats_empty_raises() -> None:
    """Empty sample list must raise ValueError."""
    with pytest.raises(ValueError, match="empty"):
        compute_latency_stats([])


def test_compute_median_odd() -> None:
    """Verify median on an odd-length sorted sample."""
    assert compute_median([1.0, 2.0, 3.0, 4.0, 5.0]) == 3.0


def test_compute_median_even() -> None:
    """Verify median on an even-length sorted sample."""
    assert compute_median([1.0, 2.0, 3.0, 4.0]) == pytest.approx(2.5)


def test_compute_median_unsorted() -> None:
    """Verify median on an unsorted sample."""
    assert compute_median([10.0, 2.0, 8.0, 4.0, 6.0]) == 6.0


def test_compute_median_single_element() -> None:
    """Verify median on a single-element sample."""
    assert compute_median([42.0]) == 42.0


def test_compute_median_empty_raises() -> None:
    """Empty sample list must raise ValueError."""
    with pytest.raises(ValueError, match="empty"):
        compute_median([])
