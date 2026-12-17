"""Parse and format human-readable durations like '90s' or '2h'."""
import re

UNITS = {'s': 1, 'm': 60, 'h': 3600, 'd': 86400}


def parse_duration(text: str) -> int:
    """Return the number of seconds in `text`, such as '90s' or '2h'."""
    match = re.fullmatch(r'(\d+)([smhd])', text.strip())
    if match is None:
        raise ValueError(f'not a duration: {text!r}')
    number, unit = match.groups()
    return int(number) * UNITS[unit]


def format_duration(seconds: int) -> str:
    """Return `seconds` as largest units first, such as '1h30m' or '1d1h1m1s'."""
    parts = []
    for unit, size in sorted(UNITS.items(), key=lambda item: -item[1]):
        count, seconds = divmod(seconds, size)
        if count:
            parts.append(f'{count}{unit}')
    return ''.join(parts) or '0s'
