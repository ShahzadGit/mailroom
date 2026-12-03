"""Subscribers and dates: read the list, count it, and work out dates."""

import csv
from dataclasses import dataclass
from datetime import date
from typing import Literal

from pydantic import BaseModel, EmailStr, Field, ValidationError, field_validator

COLUMNS = ["first_name", "last_name", "email", "group", "joined_on", "consent"]


class Subscriber(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    group: Literal["fa", "fsc", "ics"]
    joined_on: date
    consent: str = Field(min_length=1)

    @field_validator("email")
    def email_is_at_example_com(cls, email):
        if not email.endswith("@example.com"):
            raise ValueError("email is not at @example.com")
        return email


@dataclass
class Problem:
    row: int
    first_name: str
    field: str
    message: str


class BadFileError(Exception):
    pass


def read_subscribers(path, run_date):
    run_date = date.fromisoformat(run_date)
    try:
        file = open(path, newline="", encoding="utf-8")
    except FileNotFoundError:
        raise BadFileError(f"There is no file at {path}.")
    with file:
        reader = csv.DictReader(file)
        if reader.fieldnames != COLUMNS:
            raise BadFileError(
                f"{path} has the wrong columns: it needs {', '.join(COLUMNS)}."
            )
        subscribers = []
        problems = []
        row_number = 1
        for row in reader:
            row_number += 1
            first_name = row["first_name"]
            try:
                subscriber = Subscriber.model_validate(row)
            except ValidationError as error:
                for detail in error.errors():
                    field = str(detail["loc"][0])
                    problems.append(Problem(row_number, first_name, field, detail["msg"]))
                continue
            if subscriber.joined_on > run_date:
                problems.append(
                    Problem(row_number, first_name, "joined_on", "joined after the run date")
                )
                continue
            subscribers.append(subscriber)
    return subscribers, problems


def count_total(subscribers):
    return len(subscribers)


def count_by_group(subscribers):
    counts = {}
    for subscriber in subscribers:
        group = subscriber.group
        counts[group] = counts.get(group, 0) + 1
    return counts
