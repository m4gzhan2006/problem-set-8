from datetime import date
import sys

import inflect
import pytest

p = inflect.engine()


def main():
    try:
        birthday = date.fromisoformat(input("Date of Birth: "))
    except ValueError:
        sys.exit("Invalid date")
    print(to_words(get_minutes(birthday, date.today())))


def get_minutes(birthday, today):
    return (today - birthday).days * 24 * 60


def to_words(minutes):
    words = p.number_to_words(minutes, andword="")
    return words.capitalize() + " minutes"


class Jar:
    def __init__(self, capacity=12):
        if not isinstance(capacity, int) or capacity < 0:
            raise ValueError
        self._capacity = capacity
        self._size = 0

    def __str__(self):
        return "🍪" * self._size

    def deposit(self, n):
        if self._size + n > self._capacity:
            raise ValueError
        self._size += n

    def withdraw(self, n):
        if n > self._size:
            raise ValueError
        self._size -= n

    @property
    def capacity(self):
        return self._capacity

    @property
    def size(self):
        return self._size


def test_get_minutes():
    assert get_minutes(date(2021, 1, 1), date(2022, 1, 1)) == 525600
    assert get_minutes(date(2020, 1, 1), date(2021, 1, 1)) == 527040


def test_to_words():
    assert to_words(525600) == "Five hundred twenty-five thousand, six hundred minutes"
    assert to_words(1051200) == "One million, fifty-one thousand, two hundred minutes"


def test_init():
    assert Jar().capacity == 12
    with pytest.raises(ValueError):
        Jar(-1)


def test_str():
    jar = Jar()
    assert str(jar) == ""
    jar.deposit(1)
    assert str(jar) == "🍪"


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
