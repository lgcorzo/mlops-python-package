"""Latency statistics utilities for Swarm Mode telemetry."""

import math


def compute_latency_stats(samples: list[float]) -> dict[str, float]:
    """Compute min, max, mean, and p95 latency statistics from sample values."""
    if not samples:
        raise ValueError("samples must not be empty")

    ordered = sorted(float(x) for x in samples)
    count = len(ordered)
    p95_index = min(count - 1, max(0, math.ceil(0.95 * count) - 1))

    return {
        "min": ordered[0],
        "max": ordered[-1],
        "mean": sum(ordered) / count,
        "p95": ordered[p95_index],
    }


def compute_median(samples: list[float]) -> float:
    """Compute the median of a non-empty list of numeric samples.

    Args:
        samples: List of latency sample values.

    Returns:
        Median value as a float.

    Raises:
        ValueError: If ``samples`` is empty.
    """
    if not samples:
        raise ValueError("samples must not be empty")

    ordered = sorted(float(x) for x in samples)
    count = len(ordered)
    mid = count // 2
    if count % 2 == 1:
        return ordered[mid]
    return (ordered[mid - 1] + ordered[mid]) / 2.0


def compute_iqr(samples: list[float]) -> float:
    """Compute the interquartile range (Q3 - Q1) of numeric samples.

    Args:
        samples: List of latency sample values containing at least two elements.

    Returns:
        Interquartile range as a float.

    Raises:
        ValueError: If ``samples`` has fewer than two elements.
    """
    if len(samples) < 2:
        raise ValueError("samples must contain at least two elements")

    ordered = sorted(float(x) for x in samples)
    count = len(ordered)
    mid = count // 2
    lower = ordered[:mid]
    upper = ordered[mid + 1 :] if count % 2 == 1 else ordered[mid:]

    return compute_median(upper) - compute_median(lower)
