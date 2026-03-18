from datetime import datetime
from congestion_tax_calculator import get_tax


def test_highest_fee_within_60_minutes():
    dates = [
        datetime(2013, 1, 2, 8, 0),   # 13 SEK
        datetime(2013, 1, 2, 8, 20),  # 13 SEK
        datetime(2013, 1, 2, 8, 45),  # 8 SEK
    ]

    result = get_tax("car", dates)

    assert result == 13

def test_multiple_intervals():
    dates = [
        datetime(2013, 1, 2, 6, 0),
        datetime(2013, 1, 2, 7, 0),
    ]

    result = get_tax("car", dates)

    assert result == 18

def test_exactly_60_minutes_apart():
    dates = [
        datetime(2013, 1, 2, 6, 0),   # 8
        datetime(2013, 1, 2, 7, 0),   # 18 (exactly 60 min - SAME interval)
    ]

    result = get_tax("car", dates)

    assert result == 18

def test_daily_cap():
    dates = [
        datetime(2013, 1, 2, 7, 0),   # 18
        datetime(2013, 1, 2, 9, 0),   # 8
        datetime(2013, 1, 2, 15, 0),  # 13
        datetime(2013, 1, 2, 16, 0),  # 18 (same interval - becomes 18)
        datetime(2013, 1, 2, 17, 0),  # new interval - 13
    ]

    result = get_tax("car", dates)

    assert result == 57