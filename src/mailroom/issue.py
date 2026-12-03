"""The issue: read a newsletter issue and split it into its parts."""


class Issue:
    def __init__(self, text):
        self.subject = ""
        self.preview = ""
        lines = text.splitlines()
        start = 0
        for line in lines:
            if line.startswith("Subject: "):
                self.subject = line[len("Subject: "):]
            elif line.startswith("Preview: "):
                self.preview = line[len("Preview: "):]
            else:
                break
            start += 1
        self.body = "\n".join(lines[start:]).strip()
        self.links = find_links(self.body)

    def personalize(self, first_name):
        return self.body.replace("{{first_name}}", first_name)


def find_links(body):
    links = []
    start = body.find("](")
    while start != -1:
        end = body.find(")", start)
        links.append(body[start + 2:end])
        start = body.find("](", end)
    return links
