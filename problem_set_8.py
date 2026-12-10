# Problem set 8: Seasons + Cookie Jar + тесты в одном файле
# Запуск программы: python problem_set_8.py
# Запуск тестов:    pytest problem_set_8.py

from datetime import date
import sys

import inflect
import pytest

p = inflect.engine()


# ---------- Seasons ----------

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
    return p.number_to_words(minutes, andword="").capitalize() + " minutes"


# ---------- Cookie Jar ----------

class Jar:
    def __init__(self, capacity=12):
        if not isinstance(capacity, int) or capacity < 0:
            raise ValueError("Capacity must be a non-negative int")
        self._capacity = capacity
        self._size = 0

    def __str__(self):
        return "🍪" * self._size

    def deposit(self, n):
        if n < 0 or self._size + n > self._capacity:
            raise ValueError("Too many cookies")
        self._size += n

    def withdraw(self, n):
        if n < 0 or n > self._size:
            raise ValueError("Not enough cookies")
        self._size -= n

    @property
    def capacity(self):
        return self._capacity

    @property
    def size(self):
        return self._size


# ---------- Main ----------

def main():
    birth = parse_date(input("Date of Birth: "))
    if birth is None:
        sys.exit("Invalid date")
    print(minutes_to_words(minutes_since(birth, date.today())))


# ---------- Tests (pytest) ----------

def test_parse_date():
    assert parse_date("2000-01-01") == date(2000, 1, 1)
    assert parse_date("January 1, 2000") is None
    assert parse_date("2000-13-01") is None
    assert parse_date("cat") is None


def test_minutes_since():
    assert minutes_since(date(2021, 1, 1), date(2022, 1, 1)) == 525600
    assert minutes_since(date(2020, 1, 1), date(2021, 1, 1)) == 527040


def test_minutes_to_words():
    assert minutes_to_words(525600) == "Five hundred twenty-five thousand, six hundred minutes"
    assert minutes_to_words(527040) == "Five hundred twenty-seven thousand forty minutes"
    assert minutes_to_words(1051200) == "One million, fifty-one thousand, two hundred minutes"


def test_init():
    assert Jar().capacity == 12
    assert Jar().size == 0
    with pytest.raises(ValueError):
        Jar(-1)


def test_str():
    jar = Jar()
    assert str(jar) == ""
    jar.deposit(1)
    assert str(jar) == "🍪"
    jar.deposit(11)
    assert str(jar) == "🍪" * 12


def test_deposit():
    jar = Jar()
    jar.deposit(3)
    assert jar.size == 3
    with pytest.raises(ValueError):
        jar.deposit(10)


def test_withdraw():
    jar = Jar()
    jar.deposit(5)
    jar.withdraw(2)
    assert jar.size == 3
    with pytest.raises(ValueError):
        jar.withdraw(4)


if __name__ == "__main__":
    main()
