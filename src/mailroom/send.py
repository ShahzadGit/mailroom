"""The send plan: check the issue, then write one filled-in email per subscriber."""

import json

from mailroom.checks import check_issue

COMPANY_ADDRESS = "12 Leaf Lane, Portland, OR 97201"
UNSUBSCRIBE_URL = "https://imcghumak.example/unsubscribe"


def write_plan(issue, subscribers, run_date, path):
    problems = check_issue(issue)
    if problems:
        return problems

    entries = []
    for subscriber in subscribers:
        text = issue.personalize(subscriber.first_name)
        text = text.replace("{{company_address}}", COMPANY_ADDRESS)
        text = text.replace("{{unsubscribe_url}}", UNSUBSCRIBE_URL)
        entries.append({"to": subscriber.email, "subject": issue.subject, "text": text})

    plan = {"run_date": run_date, "entries": entries}
    with open(path, "w", encoding="utf-8") as file:
        json.dump(plan, file, indent=2, ensure_ascii=False)
    return []
