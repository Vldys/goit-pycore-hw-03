# Завдання 1.

import re
import random
from datetime import datetime, timedelta


def get_days_from_today(date: str) -> int | None:
    try:
        date = datetime.strptime(date, "%Y-%m-%d").date()
        today = datetime.today().date()

        delta = today - date
        return delta.days

    except (ValueError, TypeError):
        return None


today = datetime.today().date()
assert get_days_from_today(today.strftime("%Y-%m-%d")) == 0

yesterday = today - timedelta(days=1)
assert get_days_from_today(yesterday.strftime("%Y-%m-%d")) == 1

tomorrow = today + timedelta(days=1)
assert get_days_from_today(tomorrow.strftime("%Y-%m-%d")) == -1

assert get_days_from_today("invalid-date") is None


# Завдання 2.


def get_numbers_ticket(min: int, max: int, quantity: int) -> list[int]:

    available_numbers = max - min + 1

    if (
        min < 1
        or max > 1000
        or min > max
        or quantity < 1
        or quantity > available_numbers
    ):
        return []

    numbers = random.sample(range(min, max + 1), quantity)
    return sorted(numbers)


lottery_numbers = get_numbers_ticket(1, 49, 6)
print("Ваші лотерейні числа:", lottery_numbers)

assert len(lottery_numbers) == 6
assert get_numbers_ticket(1, 5, 6) == []


# Завдання 3.


def normalize_phone(phone_number: str) -> str:

    phone_number = re.sub(r"[^\d+]", "", phone_number)

    if phone_number.startswith("+"):
        return phone_number

    if phone_number.startswith("380"):
        return "+" + phone_number

    return "+38" + phone_number


# Завдання 4.


def get_upcoming_birthdays(users: list[dict]) -> list[dict]:

    today = datetime.today().date()
    end_date = today + timedelta(days=7)
    upcoming_birthdays = []

    for user in users:
        birthday = datetime.strptime(
            user["birthday"],
            "%Y.%m.%d"
        ).date()

        birthday_this_year = birthday.replace(year=today.year)

        if birthday_this_year < today:
            birthday_this_year = birthday.replace(year=today.year + 1)

        if today <= birthday_this_year <= end_date:
            congratulation_date = birthday_this_year

            if congratulation_date.weekday() == 5:
                congratulation_date += timedelta(days=2)

            elif congratulation_date.weekday() == 6:
                congratulation_date += timedelta(days=1)

            upcoming_birthdays.append({
                "name": user["name"],
                "congratulation_date": congratulation_date.strftime(
                    "%Y.%m.%d"
                )
            })

    return upcoming_birthdays
