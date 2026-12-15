"""Average daily use between two readings of one meter.

Usage: python -m rvw_tools.usage DATE:LITRES DATE:LITRES [--verbose]
"""
import argparse
import logging
import sys
from dataclasses import dataclass
from datetime import date
from decimal import ROUND_HALF_UP, Decimal

from tabulate import tabulate

log = logging.getLogger("rvw_tools.usage")
UNUSUAL_LITRES_A_DAY = 2000          # data model rule 2: flag, do not reject


class ReadingError(ValueError):
    """A reading, or a pair of readings, that cannot be used."""


@dataclass(frozen=True)
class Reading:
    read_on: date
    register_litres: int

    @classmethod
    def parse(cls, text: str) -> "Reading":
        """Turn '2026-11-01:472345' into a Reading, or raise ReadingError."""
        try:
            day, litres = text.split(":")
            return cls(date.fromisoformat(day), int(litres))
        except ValueError as exc:
            raise ReadingError(f"not DATE:LITRES: {text!r}") from exc


def average_daily_litres(earlier: Reading, later: Reading) -> Decimal:
    days = (later.read_on - earlier.read_on).days
    if days <= 0:
        raise ReadingError(f"readings must be on different days, in order (got {days} days)")
    used = later.register_litres - earlier.register_litres
    if used < 0:
        raise ReadingError(f"later reading is lower by {-used} litres")
    return (Decimal(used) / days).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="rvw_tools.usage", description=__doc__.splitlines()[0])
    parser.add_argument("earlier", help="first reading as DATE:LITRES")
    parser.add_argument("later", help="second reading as DATE:LITRES")
    parser.add_argument("--verbose", action="store_true", help="log each step")
    args = parser.parse_args(argv)
    logging.basicConfig(level=logging.DEBUG if args.verbose else logging.WARNING,
                        format="%(levelname)s %(name)s: %(message)s")
    try:
        earlier, later = Reading.parse(args.earlier), Reading.parse(args.later)
        log.debug("parsed %s and %s", earlier, later)
        a_day = average_daily_litres(earlier, later)
    except ReadingError as exc:
        log.error("%s", exc)
        return 1
    if a_day > UNUSUAL_LITRES_A_DAY:
        log.warning("%s litres a day is unusual; flag for review", a_day)
    rows = [["From", earlier.read_on, f"{Decimal(earlier.register_litres) / 1000:.3f}"],
            ["To", later.read_on, f"{Decimal(later.register_litres) / 1000:.3f}"]]
    print(tabulate(rows, headers=["", "Date", "Register (m³)"], disable_numparse=True))
    print(f"Average use: {a_day} litres a day")
    return 0


if __name__ == "__main__":
    sys.exit(main())
