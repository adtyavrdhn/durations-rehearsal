import pytest

from durations import format_duration, parse_duration


def test_parse_single_unit():
    assert parse_duration('90s') == 90
    assert parse_duration('2h') == 7200


def test_parse_multiple_units():
    assert parse_duration('1h30m') == 5400
    assert parse_duration('2d4h') == 2 * 86400 + 4 * 3600
    assert parse_duration('1m30s') == 90


def test_parse_rejects_garbage():
    with pytest.raises(ValueError):
        parse_duration('soon')
    with pytest.raises(ValueError):
        parse_duration('1h30')
    with pytest.raises(ValueError):
        parse_duration('')


def test_format():
    assert format_duration(7200) == '2h'
    assert format_duration(90) == '90s'
