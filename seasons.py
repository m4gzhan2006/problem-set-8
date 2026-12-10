from datetime import date
import sys

import inflect

p = inflect.engine()


def main():
    birth = parse_date(input("Date of Birth: "))
    if birth is None:
        sys.exit("Invalid date")
    print(minutes_to_words(minutes_since(birth, date.today())))


def parse_date(s):
    """Return a date from 'YYYY-MM-DD', or None if the format is wrong."""
    try:
        return date.fromisoformat(s.strip())
    except ValueError:
        return None


def minutes_since(birth, today):
    """Minutes between two dates (both at midnight)."""
    return round((today - birth).total_seconds() / 60)


def minutes_to_words(minutes):
    """525600 -> 'Five hundred twenty-five thousand, six hundred minutes'"""
    words = p.number_to_words(minutes, andword="")
    return words.capitalize() + " minutes"


if __name__ == "__main__":
    main()
