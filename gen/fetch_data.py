#!/usr/bin/env python3
"""Refresh live GitHub data into gen/data.json.

Needs a token in GITHUB_TOKEN (the Actions token works). Locally:
    GITHUB_TOKEN=$(gh auth token) python3 gen/fetch_data.py
"""
import datetime, json, os, urllib.request

LOGIN = "SHOnnay"
HERE = os.path.dirname(os.path.abspath(__file__))
TOKEN = os.environ["GITHUB_TOKEN"]
H = {"Authorization": f"bearer {TOKEN}", "User-Agent": "profile-readme-refresh"}


def get(url, body=None):
    req = urllib.request.Request(url, data=json.dumps(body).encode() if body else None,
                                 headers={**H, "Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req, timeout=30))


Q = """query($login:String!){user(login:$login){
  followers{totalCount}
  repositories(ownerAffiliations:OWNER, privacy:PUBLIC, first:100){totalCount nodes{stargazerCount isFork}}
  contributionsCollection{contributionCalendar{totalContributions
    weeks{contributionDays{date contributionCount}}}}}}"""
res = get("https://api.github.com/graphql", {"query": Q, "variables": {"login": LOGIN}})
if "errors" in res:
    raise SystemExit(res["errors"])
u = res["data"]["user"]

latest = None
for ev in get(f"https://api.github.com/users/{LOGIN}/events/public?per_page=50"):
    if ev["type"] != "PushEvent" or ev["repo"]["name"].lower() == f"{LOGIN}/{LOGIN}".lower():
        continue          # skip the profile repo itself (the refresh bot pushes there)
    sha = ev["payload"].get("head")
    try:
        msg = get(f"https://api.github.com/repos/{ev['repo']['name']}/commits/{sha}")["commit"]["message"].splitlines()[0]
    except Exception:
        continue
    latest = {"repo": ev["repo"]["name"].split("/")[-1], "message": msg[:64], "date": ev["created_at"]}
    break

# merged PRs in other people's PUBLIC repos (private repos never listed)
oss = {}
items = get(f"https://api.github.com/search/issues?q=author:{LOGIN}+type:pr+is:merged+-user:{LOGIN}&sort=created&order=desc&per_page=100")["items"]
for it in items:
    repo = it["repository_url"].split("repos/")[1]
    if repo not in oss:
        r = get(f"https://api.github.com/repos/{repo}")
        if r.get("private"):
            oss[repo] = None
            continue
        oss[repo] = {"repo": repo, "stars": r["stargazers_count"], "merged": 0, "latest": []}
    if oss[repo] is None:
        continue
    oss[repo]["merged"] += 1
    if len(oss[repo]["latest"]) < 3:
        oss[repo]["latest"].append({"n": it["number"], "title": it["title"][:100]})

data = {
    "oss": sorted([v for v in oss.values() if v], key=lambda v: -v["merged"]),
    "updated": datetime.date.today().isoformat(),
    "repos": u["repositories"]["totalCount"],
    "stars": sum(n["stargazerCount"] for n in u["repositories"]["nodes"] if not n["isFork"]),
    "followers": u["followers"]["totalCount"],
    "calendar": u["contributionsCollection"]["contributionCalendar"],
    "latest": latest,
}
json.dump(data, open(os.path.join(HERE, "data.json"), "w"))
print("repos", data["repos"], "contributions", data["calendar"]["totalContributions"], "latest", latest)
