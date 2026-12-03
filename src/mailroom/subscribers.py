"""Subscribers and dates: read the list, count it, and work out dates."""

import csv
from dataclasses import dataclass


@dataclass
class Subscriber:
    first_name: str
    last_name: str
    email: str
    group: str
    joined_on: str
    consent: str


def read_subscribers(path):
    subscribers = []
    with open(path, newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            subscribers.append(
                Subscriber(
                    first_name=row["first_name"],
                    last_name=row["last_name"],
                    email=row["email"],
                    group=row["group"],
                    joined_on=row["joined_on"],
                    consent=row["consent"],
                )
            )
    return subscribers


def count_total(subscribers):
    return len(subscribers)


def count_by_group(subscribers):
    counts = {}
    for subscriber in subscribers:
        group = subscriber.group
        counts[group] = counts.get(group, 0) + 1
    return counts
