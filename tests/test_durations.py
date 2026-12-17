import pytest

from durations import format_duration, parse_duration


def test_parse_single_unit():
    assert parse_duration('90s') == 90
    assert parse_duration('2h') == 7200


def test_parse_decimals():
    assert parse_duration('1.5h') == 5400
    assert parse_duration('0.5m') == 30
    assert parse_duration('1.5s') == 2
    assert parse_duration('0.5d') == 43200


def test_parse_rejects_garbage():
    with pytest.raises(ValueError):
        parse_duration('soon')


def test_parse_rejects_unknown_unit():
    with pytest.raises(ValueError):
        parse_duration('1.5x')


def test_format():
    assert format_duration(7200) == '2h'
    assert format_duration(90) == '90s'
