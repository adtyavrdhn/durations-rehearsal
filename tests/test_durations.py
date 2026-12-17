import pytest

from durations import format_duration, parse_duration


def test_parse_single_unit():
    assert parse_duration('90s') == 90
    assert parse_duration('2h') == 7200


def test_parse_rejects_garbage():
    with pytest.raises(ValueError):
        parse_duration('soon')


def test_format():
    assert format_duration(7200) == '2h'
    assert format_duration(45) == '45s'
    assert format_duration(0) == '0s'


def test_format_multiple_units():
    assert format_duration(90) == '1m30s'
    assert format_duration(5400) == '1h30m'
    assert format_duration(90061) == '1d1h1m1s'
