"""Refresh the public project snapshot with `python3 scripts/activity.py` and gh."""
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets/activity"
PROJECTS = {
    "scriptum": "Scriptum",
    "ai-dev-framework": "AI Dev Framework",
    "morpheus": "Morpheus",
}


def graphql(query, **variables):
    args = ["gh", "api", "graphql", "-f", "query=" + query]
    for name, value in variables.items():
        args.extend(["-f", f"{name}={value}"])
    return json.loads(subprocess.check_output(args))["data"]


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
    for slug, label in PROJECTS.items():
        repo = graphql(query, name=slug, author=author)["repository"]
        if repo["visibility"] != "PUBLIC":
            raise ValueError("Only public projects can appear in the snapshot")
        branch = repo["defaultBranchRef"]
        version = repo["latestRelease"]["tagName"]
        if not re.fullmatch(r"v?\d+\.\d+\.\d+", version):
            raise ValueError("Unexpected release tag")
        counts = (branch["target"]["history"]["totalCount"],
                  repo["pullRequests"]["totalCount"],
                  published_count(slug, repo["releases"]))
        yield slug, label, version, counts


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


def release_badge(version):
    width = 78 + 7 * len(version)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="20">
  <title>Release {version}</title>
  <rect width="{width}" height="20" rx="3" fill="#116688"/>
  <path d="M3 0H67V20H3Q0 20 0 17V3Q0 0 3 0" fill="#243d54"/>
  <path d="M6 5h6l5 5-5 5-6-6z" fill="none" stroke="#a5e7ff" stroke-width="1.2"/>
  <circle cx="9" cy="7.7" r="1" fill="#a5e7ff"/>
  <g font-family="Verdana,Arial,sans-serif" font-size="11" fill="white">
    <text x="21" y="14">Release</text>
    <text x="{(width+67)/2}" y="14" text-anchor="middle">{version}</text>
  </g>
</svg>
"""


def panel(totals, description):
    labels = ["My commits", "Merged PRs", "Releases"]
    icons = [
        "M-12 0h6m12 0h6M-6 0a6 6 0 1 0 12 0a6 6 0 1 0-12 0",
        "M-6-6V6m0-12Q-6 2 5 2M-9-9a3 3 0 1 0 6 0a3 3 0 1 0-6 0M-9 9a3 3 0 1 0 6 0a3 3 0 1 0-6 0M5 2a3 3 0 1 0 6 0a3 3 0 1 0-6 0",
        "M-10-10H1L11 0 0 11-10 1ZM-5-5h.5",
    ]
    columns = []
    for i, (label, icon, n) in enumerate(zip(labels, icons, totals)):
        columns.append(f"""  <g transform="translate({100+200*i},0)">
    <path d="{icon}" transform="translate({-10-9*len(str(n))},35)" stroke="#8ee4ff" stroke-linecap="round" stroke-linejoin="round" stroke-width="2.2" fill="none"/>
    <text x="16" y="46" font-size="33" fill="#fff" font-weight="bold">{n}</text>
    <text y="73" font-size="20" fill="#c3e7fc">{label}</text>
  </g>""")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 104" width="900" height="156" font-family="Arial,sans-serif" text-anchor="middle">
  <title>{description}</title>
  <defs>
    <linearGradient id="sky" x2="1" y2=".3"><stop stop-color="#10253e"/><stop offset="1" stop-color="#143e59"/></linearGradient>
    <clipPath id="edge"><rect width="600" height="104" rx="9"/></clipPath>
  </defs>
  <g clip-path="url(#edge)">
    <rect width="600" height="104" fill="url(#sky)"/>
    <path d="M0 66l29 26 22-6 37 16 53-16 25 4 28-11 23 11 24-3 46 16 38-13 27 5 41-17 17 7 9-3 35 14 42-7 45 6 30-17 8 4 21-22v50H0Z" fill="#27516c"/>
    <path d="M0 79l50 19 35-4 46 7 83-12 49 10 16-3 18 6 41-6 25 2 39-9 54 11 35-5 25 3 40-9 17 3 27-17v34H0Z" fill="#0b223b"/>
    <path d="M200 20v48m200-48v48" stroke="#42647d"/>
    <path d="M573 72v-19l12 4-12 4" stroke="#ffac67" fill="#ffac67" stroke-linejoin="round"/>
  </g>
{chr(10).join(columns)}
</svg>
"""


def main():
    projects = list(snapshot())
    totals = [sum(column) for column in zip(*(row[3] for row in projects))]
    description = (f"Across the three selected projects: {totals[0]} commits by me "
                   f"on default branches, {totals[1]} merged pull requests and "
                   f"{totals[2]} published releases.")
    lines = [
        "### GitHub activity across these projects", "",
        f'<img src="assets/activity/projects.svg" width="540" alt="{description}">',
        "", "<details>", "<summary>View breakdown by repository</summary>", "",
    ]
    for slug, label, _, (commits, prs, releases) in projects:
        url = f"https://github.com/alfredo-petri/{slug}"
        lines.append(f"- **[{label}]({url})** — [{commits} commits]({url}/commits/?author=alfredo-petri) · "
                     f"[{prs} merged PRs]({url}/pulls?q=is%3Apr+is%3Amerged) · "
                     f"[{releases} {'release' if releases == 1 else 'releases'}]({url}/releases)")
    lines.extend(["", "Commit counts cover my work on each default branch. Merged pull requests and published releases are project totals.", "", "</details>"])
    readme = ROOT / "README.md"
    text = readme.read_text()
    start, end = "<!-- activity:start -->", "<!-- activity:end -->"
    if text.count(start) != 1 or text.count(end) != 1 or text.index(start) > text.index(end):
        raise ValueError("Invalid activity markers")
    OUT.mkdir(parents=True, exist_ok=True)
    for slug, _, version, _ in projects:
        (OUT / f"{slug}.svg").write_text(release_badge(version))
    (OUT / "projects.svg").write_text(panel(totals, description))
    readme.write_text(text.split(start)[0] + "\n".join([start, *lines, end]) + text.split(end)[1])
    print(description)


if __name__ == "__main__":
    main()
