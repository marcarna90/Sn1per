import json, subprocess, time, re, urllib.request, datetime
TODAY = datetime.date(2026, 11, 29); D90 = (TODAY - datetime.timedelta(days=90)).isoformat(); D365 = (TODAY - datetime.timedelta(days=365)).isoformat()
EXTRA = {"projectdiscovery/vulnx": "C", "censys/censys-sdk-python": "A", "censys/cencli": "A", "yyhuni/lunafox": "P"}
def gh(args):
    p = subprocess.run(["gh", "api", "-X", "GET"] + args, capture_output=True, text=True)
    try: return json.loads(p.stdout)
    except Exception: return {}
def raw(path, n=4000):
    try:
        with urllib.request.urlopen(urllib.request.Request("https://raw.githubusercontent.com/" + path, headers={"User-Agent": "x"}), timeout=20) as r: return r.read(n * 2).decode("utf-8", "replace")[:n]
    except Exception: return None
d = json.load(open("verified.json")); R = d["repos"]
res = gh(["search/repositories", "-f", "q=" + " ".join("repo:" + k for k in EXTRA), "-f", "per_page=10"]); time.sleep(2.3)
for it in res.get("items", []):
    fn = it["full_name"]; r = {"full_name": fn, "asked": fn, "cat": EXTRA[fn.lower()] if fn.lower() in EXTRA else EXTRA.get(fn, "A"), "url": it["html_url"], "description": it.get("description"), "language": it.get("language"),
        "license_spdx": (it.get("license") or {}).get("spdx_id"), "license_name": (it.get("license") or {}).get("name"), "archived": it.get("archived"), "fork": it.get("fork"), "stars": it.get("stargazers_count"),
        "forks": it.get("forks_count"), "open_issues": it.get("open_issues_count"), "created_at": it.get("created_at"), "pushed_at": it.get("pushed_at"), "topics": it.get("topics"), "homepage": it.get("homepage"),
        "default_branch": it.get("default_branch"), "owner_type": (it.get("owner") or {}).get("type")}
    for since, key in ((D90, "90d"),):
        c = gh(["search/commits", "-f", f"q=repo:{fn} committer-date:>{since}", "-f", "sort=committer-date", "-f", "order=desc", "-f", "per_page=1"]); time.sleep(2.3)
        r["commits_90d"] = c.get("total_count"); r["last_commit"] = c["items"][0]["commit"]["committer"]["date"] if c.get("items") else None
    if r["commits_90d"] == 0:
        c = gh(["search/commits", "-f", f"q=repo:{fn} committer-date:>{D365}", "-f", "sort=committer-date", "-f", "order=desc", "-f", "per_page=1"]); time.sleep(2.3)
        r["commits_365d"] = c.get("total_count"); r["last_commit"] = c["items"][0]["commit"]["committer"]["date"] if c.get("items") else None
        pr = gh(["search/issues", "-f", f"q=repo:{fn} is:pr is:merged merged:>{D90}", "-f", "sort=updated", "-f", "order=desc", "-f", "per_page=1"]); time.sleep(2.3)
        r["prs_merged_90d"] = pr.get("total_count"); r["last_pr_merged"] = pr["items"][0].get("closed_at") if pr.get("items") else None
    for f in ("README.md", "readme.md"):
        t = raw(f"{fn}/HEAD/{f}")
        if t: r["readme_head"] = t; break
    for f in ("LICENSE", "LICENSE.md", "LICENSE.txt"):
        t = raw(f"{fn}/HEAD/{f}", 900)
        if t: r["license_text_head"] = re.sub(r"\s+", " ", t)[:600]; break
    R[fn] = r; print(fn, r["stars"], r["license_spdx"], r["pushed_at"][:10], "c90=", r["commits_90d"], "last=", (r.get("last_commit") or "")[:10])
json.dump(d, open("verified.json", "w"), ensure_ascii=False, indent=1)
