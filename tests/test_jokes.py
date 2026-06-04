import pytest
from jokes import JOKES, get_random_jokes


def test_get_random_jokes_default_count():
    jokes = get_random_jokes()
    assert len(jokes) == 3
    for joke in jokes:
        assert joke in JOKES


def test_get_random_jokes_custom_count():
    jokes = get_random_jokes(2)
    assert len(jokes) == 2
    assert all(joke in JOKES for joke in jokes)


def test_get_random_jokes_zero_count():
    jokes = get_random_jokes(0)
    assert jokes == []


def test_get_random_jokes_full_list():
    jokes = get_random_jokes(len(JOKES))
    assert len(jokes) == len(JOKES)
    assert set(jokes) == set(JOKES)


def test_get_random_jokes_too_many_raises_value_error():
    with pytest.raises(ValueError) as exc_info:
        get_random_jokes(100)
    error_message = str(exc_info.value)
    assert "100" in error_message
    assert "available" in error_message


def test_get_random_jokes_negative_count_raises_value_error():
    with pytest.raises(ValueError):
        get_random_jokes(-1)