from datetime import date, timedelta

DEFAULT_START_TIMES = ("08:00", "10:00", "12:00", "14:00", "16:00", "18:00")


def find_earliest_slot(booked, blocked_days, start_date, days_ahead=90,
                       start_times=DEFAULT_START_TIMES):
    if days_ahead <= 0:
        return None

    for offset in range(days_ahead):
        day = start_date + timedelta(days=offset)
        if day in blocked_days:
            continue
        for start in start_times:
            if (day, start) not in booked:
                return (day, start)
    return None


if __name__ == "__main__":
    d1 = date(2027, 2, 1)
    booked = {(d1, "08:00"), (d1, "10:00")}
    blocked = set()
    print(find_earliest_slot(booked, blocked, d1))