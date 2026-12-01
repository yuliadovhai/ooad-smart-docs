"""Function decorators (Python's @ syntax). These are not yet the GoF Decorator pattern."""

from __future__ import annotations

import functools
import time
from typing import Callable, TypeVar

T = TypeVar("T")


def timed(func: Callable[..., T]) -> Callable[..., T]:
    """Measure how long each call takes; keep the last duration (seconds) in ``wrapper.last_duration``.

    ``functools.wraps`` copies ``__name__``, ``__doc__`` and ``__wrapped__`` from ``func``.
    """

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            wrapper.last_duration = time.perf_counter() - start

    wrapper.last_duration = None
    return wrapper


def retry(times: int = 3, exceptions: tuple[type[BaseException], ...] = (Exception,), delay: float = 0.0):
    """Call the function up to ``times`` times while it raises one of ``exceptions``.

    The last exception is re-raised. Exceptions not in ``exceptions`` are not retried.
    ``times < 1`` is a ValueError. A decorator with arguments: ``retry(...)`` returns the decorator.
    """
    if times < 1:
        raise ValueError(f"times must be at least 1, got {times}")
    if delay < 0:
        raise ValueError(f"delay must not be negative, got {delay}")

    def decorator(func: Callable[..., T]) -> Callable[..., T]:
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions:
                    if attempt == times:
                        raise
                    if delay:
                        time.sleep(delay)
            raise AssertionError("unreachable")  # pragma: no cover

        return wrapper

    return decorator
