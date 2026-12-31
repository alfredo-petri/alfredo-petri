"""Refresh the public project snapshot with `python3 scripts/activity.py` and gh."""
import json
import re
import subprocess
from pathlib import Path
from string import Template
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets/activity"
HEADER = Template(Path(__file__).with_name("project-header.svg").read_text())
# Project title, subtitle and horizontal crop of the alpine panorama.
PROJECTS = {
    "scriptum": ("Scriptum", "AI agents and editorial governance", 0),
    "ai-dev-framework": ("AI Dev Framework", "Supervised workflows for AI agents", 320),
    "morpheus": ("Morpheus", "Programmable design systems", 640),
}


def graphql(query, **variables):
    args = ["gh", "api", "graphql", "-f", "query=" + query]
    for name, value in variables.items():
        args.extend(["-f", f"{name}={value}"])
    return json.loads(subprocess.check_output(args))["data"]


def published_version(slug, repo):
    # The CLI is published to npm without a GitHub Release for every version.
    if slug == "ai-dev-framework":
        with urlopen("https://registry.npmjs.org/@alfredo-petri%2fai-dev-framework/latest",
                     timeout=15) as response:
            version = "v" + json.load(response)["version"]
    else:
        version = repo["latestRelease"]["tagName"]
    if not re.fullmatch(r"v?[0-9]+\.[0-9]+\.[0-9]+", version):
        raise ValueError(f"Unexpected published version for {slug}")
    return version


def snapshot():
    author = graphql('query { user(login: "alfredo-petri") { id } }')["user"]["id"]
    query = """
    query($author: ID!, $name: String!) {
      repository(owner: "alfredo-petri", name: $name) {
        visibility
        defaultBranchRef { target { ... on Commit { history(author: {id: $author}) { totalCount } } } }
        pullRequests(states: MERGED) { totalCount }
        releases(first: 100) { nodes { isDraft } pageInfo { endCursor hasNextPage } }
        latestRelease { tagName }
      }
    }"""
    for slug in PROJECTS:
        repo = graphql(query, name=slug, author=author)["repository"]
        if repo["visibility"] != "PUBLIC":
            raise ValueError("Only public projects can appear in the snapshot")
        branch = repo["defaultBranchRef"]
        version = published_version(slug, repo)
        counts = (branch["target"]["history"]["totalCount"],
                  repo["pullRequests"]["totalCount"],
                  published_count(slug, repo["releases"]))
        yield slug, version, counts


def published_count(slug, page):
    total = 0
    while True:
        total += sum(not r["isDraft"] for r in page["nodes"])
        if not page["pageInfo"]["hasNextPage"]:
            return total
        page = graphql("""
          query($name: String!, $cursor: String!) {
            repository(owner: "alfredo-petri", name: $name) {
              releases(first: 100, after: $cursor) { nodes { isDraft } pageInfo { endCursor hasNextPage } }
            }
          }""", name=slug, cursor=page["pageInfo"]["endCursor"])["repository"]["releases"]


def project_header(slug, version, counts):
    name, subtitle, crop = PROJECTS[slug]
    release_label = "GitHub release" if slug == "ai-dev-framework" else "Release"
    metrics = []
    for label, value in zip(("My commit", "Merged PR", release_label), counts):
        if value:
            metrics.append(f"{label}{'s' if value != 1 else ''}: {value}")
    return HEADER.substitute(name=name, subtitle=subtitle, version=version,
                             crop=crop, metrics=" · ".join(metrics))


def main():
    projects = list(snapshot())
    OUT.mkdir(parents=True, exist_ok=True)
    for slug, version, counts in projects:
        (OUT / f"{slug}-header.svg").write_text(project_header(slug, version, counts))
        print(slug, version, counts)


if __name__ == "__main__":
    main()
