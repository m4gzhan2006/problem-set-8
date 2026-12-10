from datetime import date

from seasons import parse_date, minutes_since, minutes_to_words


def test_parse_date():
    assert parse_date("2000-01-01") == date(2000, 1, 1)
    assert parse_date("January 1, 2000") is None
    assert parse_date("2000-13-01") is None
    assert parse_date("cat") is None


def test_minutes_since():
    assert minutes_since(date(2021, 1, 1), date(2022, 1, 1)) == 525600
    assert minutes_since(date(2020, 1, 1), date(2021, 1, 1)) == 527040
    assert minutes_since(date(2020, 1, 1), date(2022, 1, 1)) == 1052640


def test_minutes_to_words():
    assert minutes_to_words(525600) == "Five hundred twenty-five thousand, six hundred minutes"
    assert minutes_to_words(527040) == "Five hundred twenty-seven thousand forty minutes"
    assert minutes_to_words(1051200) == "One million, fifty-one thousand, two hundred minutes"
