"""The commands: the only module that prints."""

import sys
from datetime import date

from mailroom.subscribers import (
    BadFileError,
    count_by_group,
    count_total,
    read_subscribers,
)

USAGE = "Usage: uv run mailroom subscribers | uv run mailroom import <file>"


def print_problems(problems):
    for problem in problems:
        print(
            f"rejected: row {problem.row} ({problem.first_name}): "
            f"{problem.field}: {problem.message}"
        )


def read_or_stop(path):
    try:
        return read_subscribers(path, date.today().isoformat())
    except BadFileError as error:
        print(error)
        sys.exit(2)


def subscribers_command():
    subscribers, problems = read_or_stop("data/subscribers.csv")
    print(f"Total: {count_total(subscribers)}")
    for group, count in count_by_group(subscribers).items():
        print(f"{group}: {count}")
    print_problems(problems)
    if problems:
        sys.exit(1)


def import_command(path):
    subscribers, problems = read_or_stop(path)
    for subscriber in subscribers:
        print(f"accepted: {subscriber.first_name} {subscriber.last_name} <{subscriber.email}>")
    print_problems(problems)
    if problems:
        sys.exit(1)


def main():
    if len(sys.argv) == 2 and sys.argv[1] == "subscribers":
        subscribers_command()
    elif len(sys.argv) == 3 and sys.argv[1] == "import":
        import_command(sys.argv[2])
    else:
        print(USAGE)
