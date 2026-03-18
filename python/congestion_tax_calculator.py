from datetime import datetime, timedelta

EXEMPT_VEHICLES = {
    "motorcycle",
    "tractor",
    "emergency",
    "diplomat",
    "foreign",
    "military",
    "bus"
}

def get_tax(vehicle_type: str, dates: list):
    if not dates: # Catches if there is an empty list (while this is also done in the endpoint, it also makes the function more robust if used elsewhere - like from unit tests)
        return 0 

    total_fee = 0 # Total fee consists of intervals
    interval_start = dates[0]
    max_fee_in_interval = get_toll_fee(interval_start, vehicle_type)

    for date in dates[1:]: # Loop through the dates, starting from the second one since the first one is already used to initialize the interval
        fee = get_toll_fee(date, vehicle_type)
        minutes = (date - interval_start).total_seconds() / 60

        if minutes <= 60: # If the time difference is within 60 minutes, take the highest individual fee. So 6AM and 7AM would be in the same interval, but 6AM and 7:01AM would be in different intervals
            max_fee_in_interval = max(max_fee_in_interval, fee) # Update the max fee in the interval if the current fee is higher
        else:
            total_fee += max_fee_in_interval
            interval_start = date
            max_fee_in_interval = fee 

    total_fee += max_fee_in_interval

    return min(total_fee, 60) # The maximum fee per day is 60 sek, so if the total fee exceeds 60, return 60 instead


def get_toll_fee(date: datetime, vehicle_type: str) -> int:
    if is_toll_free_date(date) or is_toll_free_vehicle(vehicle_type):
        return 0

    hour = date.hour
    minute = date.minute

    if hour == 6 and minute <= 29:
        return 8
    elif hour == 6 and minute <= 59:
        return 13
    elif hour == 7 and minute <= 59:
        return 18
    elif hour == 8 and minute <= 29:
        return 13
    elif (hour == 8 and minute >= 30) or (9 <= hour <= 14):
        return 8
    elif hour == 15 and minute <= 29:
        return 13
    elif hour == 15 and minute >= 30:
        return 18
    elif hour == 16 and minute <= 59:
        return 18
    elif hour == 17 and minute <= 59:
        return 13
    elif hour == 18 and minute <= 29:
        return 8
    else:
        return 0

def is_toll_free_date(date: datetime):
    if date.weekday() >= 5: # If it's saturday, 5, or sunday, 6 it's toll-free
        return True

    if date.year != 2013:
        return False

    holidays = { # Month, Day
        (1, 1), (1, 6),
        (3, 29), (3, 31),
        (4, 1), 
        (5, 1), (5, 9), (5, 19),
        (6, 6), (6, 22), 
        (11, 2),  
        (12, 25), (12, 26) 
    }

    # July is always toll-free
    if date.month == 7:
        return True

    # Check if today is a holiday
    if (date.month, date.day) in holidays:
        return True

    # Check if tomorrow is a holiday (day before holiday is not charged rule)
    tomorrow = date + timedelta(days=1)
    if (tomorrow.month, tomorrow.day) in holidays:
        return True

    return False

def is_toll_free_vehicle(vehicle_type: str) -> bool:
    return vehicle_type.lower() in EXEMPT_VEHICLES