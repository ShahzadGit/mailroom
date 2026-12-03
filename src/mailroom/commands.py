"""The commands: the only module that prints."""

import os
import sys
from datetime import date

from mailroom.issue import Issue
from mailroom.send import write_plan
from mailroom.subscribers import (
    BadFileError,
    count_by_group,
    count_total,
    read_subscribers,
)

USAGE = (
    "Usage: uv run mailroom subscribers"
    " | uv run mailroom import <file>"
    " | uv run mailroom send <issue> --dry-run [--run-date YYYY-MM-DD]"
)
PLAN_PATH = "outbox/plan.json"


def stop(sentence):
    print(sentence)
    sys.exit(2)


def print_problems(problems):
    for problem in problems:
        print(
            f"rejected: row {problem.row} ({problem.first_name}): "
            f"{problem.field}: {problem.message}"
        )


def read_or_stop(path, run_date):
    try:
        return read_subscribers(path, run_date)
    except BadFileError as error:
        stop(str(error))


def subscribers_command():
    subscribers, problems = read_or_stop("data/subscribers.csv", date.today().isoformat())
    print(f"Total: {count_total(subscribers)}")
    for group, count in count_by_group(subscribers).items():
        print(f"{group}: {count}")
    print_problems(problems)
    if problems:
        sys.exit(1)


def import_command(path):
    subscribers, problems = read_or_stop(path, date.today().isoformat())
    for subscriber in subscribers:
        print(f"accepted: {subscriber.first_name} {subscriber.last_name} <{subscriber.email}>")
    print_problems(problems)
    if problems:
        sys.exit(1)


def send_command(args):
    if not args or args[0].startswith("--"):
        stop(USAGE)
    issue_path = args[0]
    options = args[1:]

    if "--dry-run" not in options:
        stop("Only a dry run works for now: add --dry-run.")

    run_date = date.today().isoformat()
    if "--run-date" in options:
        place = options.index("--run-date")
        if place + 1 >= len(options):
            stop("--run-date needs a date, like 2026-12-07.")
        run_date = options[place + 1]
    try:
        date.fromisoformat(run_date)
    except ValueError:
        stop(f"{run_date} is not a date like 2026-12-07.")

    try:
        with open(issue_path, encoding="utf-8") as file:
            issue = Issue(file.read())
    except FileNotFoundError:
        stop(f"There is no file at {issue_path}.")

    subscribers, problems = read_or_stop("data/subscribers.csv", run_date)
    if problems:
        print_problems(problems)
        print("No plan written.")
        sys.exit(1)

    os.makedirs("outbox", exist_ok=True)
    issue_problems = write_plan(issue, subscribers, run_date, PLAN_PATH)
    if issue_problems:
        for problem in issue_problems:
            print(f"problem: {problem}")
        print("No plan written.")
        sys.exit(1)
    print(f"Wrote {PLAN_PATH}: {len(subscribers)} emails for {run_date}.")


def main():
    args = sys.argv[1:]
    if args == ["subscribers"]:
        subscribers_command()
    elif len(args) == 2 and args[0] == "import":
        import_command(args[1])
    elif args and args[0] == "send":
        send_command(args[1:])
    else:
        print(USAGE)
