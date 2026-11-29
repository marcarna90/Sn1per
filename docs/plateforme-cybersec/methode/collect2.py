#!/usr/bin/env python3
"""Vérifie chaque dépôt candidat à la source : métadonnées GitHub, activité (commits), licence, README."""
import json, subprocess, time, sys, re, datetime, urllib.request, urllib.error

TODAY = datetime.date(2026, 11, 29)
D90 = (TODAY - datetime.timedelta(days=90)).isoformat()
OUT = "verified.json"

C = {  # categorie -> dépôts candidats
 "A": "owasp-amass/amass projectdiscovery/subfinder tomnomnom/assetfinder projectdiscovery/httpx projectdiscovery/katana laramies/theHarvester projectdiscovery/dnsx projectdiscovery/asnmap projectdiscovery/tlsx projectdiscovery/uncover smicallef/spiderfoot lanmaster53/recon-ng blechschmidt/massdns projectdiscovery/wappalyzergo testssl/testssl.sh projectdiscovery/cdncheck blacklanternsecurity/bbot lissy93/web-check censys/censys-python achillean/shodan-python urbanadventurer/WhatWeb",
 "P": "1N3/Sn1per six2dez/reconftw j3ssie/osmedeus yogeshojha/rengine pablosnt/rekono OWASP/Nettacker PhonePe/mantis yyhuni/xingrin natlas/natlas cloudquery/cloudquery",
 "B": "nmap/nmap robertdavidgraham/masscan projectdiscovery/naabu RustScan/RustScan zmap/zmap zmap/zgrab2 vulnersCom/nmap-vulners",
 "C": "projectdiscovery/nuclei projectdiscovery/nuclei-templates projectdiscovery/cvemap greenbone/openvas-scanner greenbone/gvmd greenbone/gsa sullo/nikto aquasecurity/trivy anchore/grype google/osv-scanner jeremylong/DependencyCheck DependencyTrack/dependency-track prowler-cloud/prowler nccgroup/ScoutSuite bridgecrewio/checkov future-architect/vuls opencve/opencve CVEProject/cvelistV5 cisagov/vulnrichment RedHatProductSecurity/cvss google/osv.dev",
 "D": "zaproxy/zaproxy wapiti-scanner/wapiti sqlmapproject/sqlmap ffuf/ffuf OJ/gobuster epi052/feroxbuster wpscanteam/wpscan OWASP/wstg OWASP/ASVS juice-shop/juice-shop OWASP/crAPI PortSwigger/burp-extensions-montoya-api andresriancho/w3af",
 "E": "celery/celery temporalio/temporal PrefectHQ/prefect apache/airflow rabbitmq/rabbitmq-server redis/redis valkey-io/valkey n8n-io/n8n hibiken/asynq riverqueue/river nats-io/nats-server argoproj/argo-workflows dagster-io/dagster hatchet-dev/hatchet",
 "F": "rapid7/metasploit-framework BishopFox/sliver mitre/caldera redcanaryco/atomic-red-team mitre-attack/attack-stix-data mitre-attack/mitreattack-python mitre-attack/attack-navigator projectdiscovery/interactsh",
 "G": "langchain-ai/langchain langchain-ai/langgraph run-llama/llama_index ollama/ollama vllm-project/vllm anthropics/anthropic-sdk-python openai/openai-python googleapis/python-genai modelcontextprotocol/python-sdk modelcontextprotocol/modelcontextprotocol BerriAI/litellm langfuse/langfuse promptfoo/promptfoo NVIDIA/garak Azure/PyRIT GreyDGL/PentestGPT qdrant/qdrant pgvector/pgvector pydantic/pydantic-ai ipa-lab/hackingBuddyGPT 0x4m4/hexstrike-ai GH05TCREW/pentestagent",
 "H": "postgres/postgres mongodb/mongo elastic/elasticsearch opensearch-project/OpenSearch timescale/timescaledb neo4j/neo4j apache/age ClickHouse/ClickHouse",
 "I": "moby/moby kubernetes/kubernetes hashicorp/terraform opentofu/opentofu ansible/ansible prometheus/prometheus grafana/grafana open-telemetry/opentelemetry-collector hashicorp/vault openbao/openbao falcosecurity/falco",
 "K": "open-policy-agent/opa cedar-policy/cedar casbin/casbin keycloak/keycloak ory/kratos zitadel/zitadel google/gvisor firecracker-microvm/firecracker kata-containers/kata-containers getsops/sops ossf/scorecard sigstore/cosign anchore/syft",
 "J": "DefectDojo/django-DefectDojo infobyte/faraday dradis/dradis-ce SerpicoProject/Serpico Syslifters/sysreptor Kozea/WeasyPrint gotenberg/gotenberg wazuh/wazuh OpenCTI-Platform/opencti MISP/MISP TheHive-Project/TheHive",
}
CAND = {}
for cat, s in C.items():
    for r in s.split():
        CAND[r.lower()] = {"query_name": r, "cat": cat}


import concurrent.futures as cf, threading
D365 = (TODAY - datetime.timedelta(days=365)).isoformat()

def gh(args, retries=5):
    for i in range(retries):
        p = subprocess.run(["gh", "api", "-X", "GET"] + args, capture_output=True, text=True)
        if p.returncode == 0:
            try: return json.loads(p.stdout)
            except Exception: return None
        err = (p.stderr + p.stdout).lower()
        if "rate limit" in err or "secondary" in err or "abuse" in err: time.sleep(25); continue
        return {"_error": (p.stderr + p.stdout)[:200]}
    return {"_error": "rate-limited"}

def raw(path, n=3000):
    try:
        req = urllib.request.Request("https://raw.githubusercontent.com/" + path, headers={"User-Agent": "catalogue-verif"})
        with urllib.request.urlopen(req, timeout=20) as r: return r.read(n * 2).decode("utf-8", "replace")[:n]
    except Exception: return None

def fetch_text(fn):
    o = {}
    for f in ("README.md", "readme.md", "README.rst", "README"):
        t = raw(f"{fn}/HEAD/{f}", 4000)
        if t: o["readme_head"] = t; o["readme_file"] = f; break
    for f in ("LICENSE", "LICENSE.md", "LICENSE.txt", "COPYING", "LICENCE", "LICENSE-MIT", "LICENSE.rst"):
        t = raw(f"{fn}/HEAD/{f}", 900)
        if t: o["license_text_head"] = re.sub(r"\s+", " ", t)[:600]; o["license_file"] = f; break
    return fn, o

names = list(CAND); data = {}; missing = []
for i in range(0, len(names), 7):
    batch = names[i:i + 7]
    res = gh(["search/repositories", "-f", "q=" + " ".join("repo:" + CAND[n]["query_name"] for n in batch), "-f", "per_page=30"]); time.sleep(2.3)
    for it in (res or {}).get("items", []) if isinstance(res, dict) else []: data[it["full_name"].lower()] = it
print("lots OK :", len(data), "/", len(names), file=sys.stderr, flush=True)

repos = {}; renamed = []
for n in names:
    c = CAND[n]; it = data.get(n)
    if not it:
        nm = c["query_name"].split("/")[1]
        res = gh(["search/repositories", "-f", "q=" + nm + " in:name", "-f", "sort=stars", "-f", "per_page=8"]); time.sleep(2.3)
        ok = [x for x in (res.get("items", []) if isinstance(res, dict) else []) if x["name"].lower() == nm.lower() and x["stargazers_count"] >= 400]
        if ok: it = ok[0]; renamed.append([c["query_name"], it["full_name"]])
        else: missing.append(c["query_name"]); continue
    fn = it["full_name"]
    repos[fn] = {"full_name": fn, "asked": c["query_name"], "cat": c["cat"], "url": it["html_url"], "description": it.get("description"), "language": it.get("language"),
        "license_spdx": (it.get("license") or {}).get("spdx_id"), "license_name": (it.get("license") or {}).get("name"), "archived": it.get("archived"), "fork": it.get("fork"),
        "stars": it.get("stargazers_count"), "forks": it.get("forks_count"), "open_issues": it.get("open_issues_count"), "created_at": it.get("created_at"),
        "pushed_at": it.get("pushed_at"), "topics": it.get("topics"), "homepage": it.get("homepage"), "default_branch": it.get("default_branch"), "owner_type": (it.get("owner") or {}).get("type")}
print("métadonnées :", len(repos), "| renommés:", renamed, "| introuvables:", missing, file=sys.stderr, flush=True)

meta = {"fetched_at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%MZ"), "d90": D90, "d365": D365, "renamed": renamed, "missing": missing}
lock = threading.Lock()
def save():
    with lock: json.dump({**meta, "repos": repos}, open(OUT, "w"), ensure_ascii=False, indent=1)
save()
# lecture des README et licences en parallèle (indépendant du quota de recherche)
pool = cf.ThreadPoolExecutor(max_workers=8)
futs = [pool.submit(fetch_text, fn) for fn in repos]

def commits(fn, since):
    q = f"repo:{fn} committer-date:>{since}"
    r = gh(["search/commits", "-f", "q=" + q, "-f", "sort=committer-date", "-f", "order=desc", "-f", "per_page=1"]); time.sleep(2.3)
    if isinstance(r, dict) and "total_count" in r:
        return r["total_count"], (r["items"][0]["commit"]["committer"]["date"] if r.get("items") else None)
    return None, None

for k, fn in enumerate(list(repos), 1):
    r = repos[fn]
    r["commits_90d"], r["last_commit"] = commits(fn, D90)
    if r["commits_90d"] == 0:
        r["commits_365d"], r["last_commit"] = commits(fn, D365)
        pr = gh(["search/issues", "-f", f"q=repo:{fn} is:pr is:merged merged:>{D90}", "-f", "sort=updated", "-f", "order=desc", "-f", "per_page=1"]); time.sleep(2.3)
        if isinstance(pr, dict) and "total_count" in pr:
            r["prs_merged_90d"] = pr["total_count"]; r["last_pr_merged"] = pr["items"][0].get("closed_at") if pr.get("items") else None
    if k % 10 == 0: save(); print("activité :", k, "/", len(repos), file=sys.stderr, flush=True)
for f in futs:
    fn, o = f.result()
    repos[fn].update(o)
save(); print("TERMINÉ", len(repos), file=sys.stderr, flush=True)
