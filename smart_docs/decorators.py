"""Function decorators (Python's @ syntax). These are not yet the GoF Decorator pattern."""

from __future__ import annotations

from typing import Callable, TypeVar

T = TypeVar("T")


def timed(func: Callable[..., T]) -> Callable[..., T]:
    """Measure how long each call takes; keep the last duration (seconds) in ``wrapper.last_duration``.

    TODO: implement. Keep the name and docstring of ``func`` (functools.wraps).
    """
    raise NotImplementedError


def retry(times: int = 3, exceptions: tuple[type[BaseException], ...] = (Exception,), delay: float = 0.0):
    """Call the function up to ``times`` times while it raises one of ``exceptions``.

    The last exception is re-raised. Exceptions not in ``exceptions`` are not retried.
    ``times < 1`` is a ValueError. TODO: implement (a decorator with arguments).
    """
    raise NotImplementedError
