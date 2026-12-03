"""The checks: find the problems in an issue."""

SUBJECT_LIMIT = 50
PREVIEW_LIMIT = 90


def check_issue(issue):
    problems = []

    if not issue.subject:
        problems.append("The issue has no 'Subject:' line at the top.")
    elif len(issue.subject) > SUBJECT_LIMIT:
        problems.append(
            f"The subject is {len(issue.subject)} characters; the limit is {SUBJECT_LIMIT}."
        )

    if not issue.preview:
        problems.append("The issue has no 'Preview:' line at the top.")
    elif len(issue.preview) > PREVIEW_LIMIT:
        problems.append(
            f"The preview is {len(issue.preview)} characters; the limit is {PREVIEW_LIMIT}."
        )

    if "{{first_name}}" not in issue.body:
        problems.append("The issue does not greet the reader with {{first_name}}.")

    if len(issue.links) != 1:
        problems.append(f"The issue has {len(issue.links)} links; it needs exactly 1.")
    elif not issue.links[0].startswith("https://"):
        problems.append("The link does not start with https://.")

    has_reason = False
    has_unsubscribe = False
    for line in issue.body.splitlines():
        if line.startswith("You're getting this because"):
            has_reason = True
        if "Unsubscribe: {{unsubscribe_url}}" in line:
            has_unsubscribe = True
    if not (has_reason and has_unsubscribe):
        problems.append(
            "The issue is missing the footer: a line starting \"You're getting this because\""
            " and a line with \"Unsubscribe: {{unsubscribe_url}}\"."
        )

    return problems
