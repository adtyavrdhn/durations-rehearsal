"""Parse and format human-readable durations like '90s' or '2h'."""
import re

UNITS = {'s': 1, 'm': 60, 'h': 3600, 'd': 86400}


def parse_duration(text: str) -> int:
    """Return the number of seconds in `text`, such as '90s', '2h' or '1h30m'."""
    stripped = text.strip()
    if re.fullmatch(r'(\d+[smhd])+', stripped) is None:
        raise ValueError(f'not a duration: {text!r}')
    return sum(int(number) * UNITS[unit] for number, unit in re.findall(r'(\d+)([smhd])', stripped))


def format_duration(seconds: int) -> str:
    """Return `seconds` in the largest unit that divides it, such as '2h'."""
    for unit, size in sorted(UNITS.items(), key=lambda item: -item[1]):
        if seconds % size == 0:
            return f'{seconds // size}{unit}'
    return f'{seconds}s'
