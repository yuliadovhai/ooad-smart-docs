import pytest

from smart_docs.decorators import retry, timed


def test_timed_returns_result_and_measures():
    @timed
    def add(a, b):
        return a + b

    assert add(2, 3) == 5
    assert add.last_duration is not None and add.last_duration >= 0


def test_timed_keeps_name_and_docstring():
    @timed
    def hello():
        """Says hello."""

    assert hello.__name__ == "hello"
    assert hello.__doc__ == "Says hello."


def test_retry_succeeds_after_failures():
    calls = []

    @retry(times=3)
    def flaky():
        calls.append(1)
        if len(calls) < 3:
            raise ConnectionError("network")
        return "ok"

    assert flaky() == "ok"
    assert len(calls) == 3


def test_retry_gives_up_and_reraises():
    calls = []

    @retry(times=2, exceptions=(ConnectionError,))
    def broken():
        calls.append(1)
        raise ConnectionError("down")

    with pytest.raises(ConnectionError):
        broken()
    assert len(calls) == 2


def test_retry_does_not_retry_other_exceptions():
    calls = []

    @retry(times=5, exceptions=(ConnectionError,))
    def bug():
        calls.append(1)
        raise ValueError("bug")

    with pytest.raises(ValueError):
        bug()
    assert len(calls) == 1


def test_retry_rejects_zero_times():
    with pytest.raises(ValueError):
        retry(times=0)
