"""Main package for humanize."""

from __future__ import annotations

__lazy_modules__ = {
    "humanize._version",
    "humanize.filesize",
    "humanize.i18n",
    "humanize.lists",
    "humanize.number",
    "humanize.time",
}

from humanize.filesize import naturalsize
from humanize.i18n import activate, deactivate, decimal_separator, thousands_separator
from humanize.lists import natural_list
from humanize.number import (
    apnumber,
    clamp,
    fractional,
    intcomma,
    intword,
    metric,
    ordinal,
    scientific,
)
from humanize.time import (
    naturaldate,
    naturalday,
    naturaldelta,
    naturaltime,
    precisedelta,
)

from ._version import __version__

__all__ = [
    "__version__",
    "activate",
    "apnumber",
    "clamp",
    "deactivate",
    "decimal_separator",
    "fractional",
    "intcomma",
    "intword",
    "metric",
    "natural_list",
    "naturaldate",
    "naturalday",
    "naturaldelta",
    "naturalsize",
    "naturaltime",
    "ordinal",
    "precisedelta",
    "scientific",
    "thousands_separator",
]

def compact_number(value: int | float) -> str:
    """Format large numbers compactly, e.g. 1250 -> '1.2K'."""
    num = float(value)
    abs_num = abs(num)
    for suffix, threshold in (("B", 1_000_000_000), ("M", 1_000_000), ("K", 1_000)):
        if abs_num >= threshold:
            return f"{num / threshold:.1f}{suffix}"
    return str(int(num)) if num.is_integer() else str(num)

def compact_number(value: int | float) -> str:
    """Format large numbers compactly, e.g. 1250 -> '1.2K'."""
    num = float(value)
    abs_num = abs(num)
    for suffix, threshold in (("B", 1_000_000_000), ("M", 1_000_000), ("K", 1_000)):
        if abs_num >= threshold:
            return f"{num / threshold:.1f}{suffix}"
    return str(int(num)) if num.is_integer() else str(num)
