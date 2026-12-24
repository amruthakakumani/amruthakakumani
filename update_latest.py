"""Write the most recent commits from the current projects into README.md."""

import json
import os
import re
import urllib.error
import urllib.request
from pathlib import Path

OWNER = "amruthakakumani"
PROJECTS = {
    "RAG from First Principles": "data-science-to-rag-agents",
    "PubMed Evidence Agent": "pubmed-evidence-agent",
    "Causal Inference Agent": "causal-analyst-agent",
}
SHOWN = 3


def commits(repo):
    request = urllib.request.Request(
        f"https://api.github.com/repos/{OWNER}/{repo}/commits?per_page={SHOWN}"
    )
    if token := os.environ.get("GITHUB_TOKEN"):
        request.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return json.load(response)
    except urllib.error.HTTPError as error:
        if error.code == 409:  # the repository has no commits yet
            return []
        raise


def main():
    found = []
    for project, repo in PROJECTS.items():
        for item in commits(repo):
            message = re.sub(r"([\\`*_\[\]<>|])", r"\\\1", item["commit"]["message"].splitlines()[0])
            date = item["commit"]["author"]["date"][:10]
            found.append((item["commit"]["author"]["date"], date, project, message, item["html_url"]))
    lines = [
        f"- {date} · **{project}**: [{message}]({url})"
        for _, date, project, message, url in sorted(found, reverse=True)[:SHOWN]
    ]
    readme = Path(__file__).with_name("README.md")
    text = readme.read_text(encoding="utf-8")
    start, end = "<!-- latest:start -->", "<!-- latest:end -->"
    before, rest = text.split(start)
    after = rest.split(end)[1]
    readme.write_text(before + "\n".join([start, *lines, end]) + after, encoding="utf-8")


if __name__ == "__main__":
    main()
