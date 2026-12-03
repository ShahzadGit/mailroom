"""The commands: the only module that prints."""

import sys

from mailroom.subscribers import count_by_group, count_total, read_subscribers


def main():
    if len(sys.argv) < 2 or sys.argv[1] != "subscribers":
        print("Usage: uv run mailroom.py subscribers")
        return

    subscribers = read_subscribers("data/subscribers.csv")
    print(f"Total: {count_total(subscribers)}")
    for group, count in count_by_group(subscribers).items():
        print(f"{group}: {count}")
