# -*- coding: utf-8 -*-
import json, csv, datetime, os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes_a import N
import notes_fix  # noqa: F401  (complète et corrige N)

T = datetime.date(2026, 11, 29)
DATA = json.load(open("verified.json", encoding="utf-8")); R = DATA["repos"]
OUT = "/home/user/Sn1per/docs/plateforme-cybersec"; os.makedirs(OUT, exist_ok=True)
VER = DATA["fetched_at"][:10]

CAT = {"A": "Reconnaissance et OSINT", "L": "Plateformes intégrées (concurrents et inspirations)", "B": "Découverte réseau et scan",
       "C": "Évaluation des vulnérabilités et données de vulnérabilités", "D": "Sécurité des applications web", "E": "Orchestration, files et automatisation",
       "F": "Frameworks offensifs et référentiels d'attaque (usage autorisé uniquement)", "G": "Intelligence artificielle et security intelligence",
       "H": "Bases de données et data intelligence", "I": "Infrastructure et DevSecOps", "K": "Contrôles de sécurité de la plateforme (autorisation, isolation, secrets, identité)",
       "J": "Reporting et gestion des vulnérabilités"}
ORDER = ["A", "L", "B", "C", "D", "E", "F", "G", "H", "I", "K", "J"]
SEL = {
 "A": "owasp-amass/amass projectdiscovery/subfinder tomnomnom/assetfinder projectdiscovery/httpx projectdiscovery/katana projectdiscovery/uncover laramies/theHarvester blacklanternsecurity/bbot smicallef/spiderfoot testssl/testssl.sh censys/censys-sdk-python",
 "L": "1N3/Sn1per six2dez/reconftw j3ssie/osmedeus yogeshojha/rengine pablosnt/rekono OWASP/Nettacker",
 "B": "nmap/nmap robertdavidgraham/masscan projectdiscovery/naabu bee-san/RustScan",
 "C": "projectdiscovery/nuclei projectdiscovery/nuclei-templates projectdiscovery/vulnx greenbone/openvas-scanner greenbone/gvmd sullo/nikto aquasecurity/trivy CVEProject/cvelistV5 cisagov/vulnrichment",
 "D": "zaproxy/zaproxy wapiti-scanner/wapiti sqlmapproject/sqlmap ffuf/ffuf OWASP/wstg juice-shop/juice-shop",
 "E": "celery/celery temporalio/temporal PrefectHQ/prefect apache/airflow rabbitmq/rabbitmq-server redis/redis n8n-io/n8n",
 "F": "rapid7/metasploit-framework BishopFox/sliver apache/caldera redcanaryco/atomic-red-team mitre-attack/attack-stix-data",
 "G": "langchain-ai/langchain langchain-ai/langgraph run-llama/llama_index ollama/ollama vllm-project/vllm anthropics/anthropic-sdk-python openai/openai-python googleapis/python-genai BerriAI/litellm qdrant/qdrant pgvector/pgvector GreyDGL/PentestGPT",
 "H": "postgres/postgres mongodb/mongo elastic/elasticsearch opensearch-project/OpenSearch",
 "I": "moby/moby kubernetes/kubernetes hashicorp/terraform opentofu/opentofu ansible/ansible prometheus/prometheus grafana/grafana open-telemetry/opentelemetry-collector hashicorp/vault",
 "K": "openbao/openbao open-policy-agent/opa keycloak/keycloak gvisor/gvisor firecracker-microvm/firecracker getsops/sops",
 "J": "DefectDojo/django-DefectDojo infobyte/faraday dradis/dradis-ce BuffaloWill/Serpico Syslifters/sysreptor Kozea/WeasyPrint",
}
SEL = {k: v.split() for k, v in SEL.items()}
for k, lst in SEL.items():
    for fn in lst:
        assert fn in R, ("absent des données", fn)
        assert fn in N, ("fiche d'analyse manquante", fn)

# ---------------- Lecture des licences (faits : API GitHub + texte des fichiers de licence lus) ----------------
LIC = {  # surcharges pour les dépôts que GitHub n'a pas classés automatiquement, d'après le TEXTE de licence lu
 "owasp-amass/amass": ("Apache-2.0 (texte : « License: Apache2.0 »)", "perm"),
 "nmap/nmap": ("NPSL 0.95 : licence personnalisée basée sur la GPLv2 mais incompatible avec elle ; licence commerciale OEM pour redistribuer", "spec"),
 "sullo/nikto": ("GPL-3.0 pour le code ; fichiers de base de données hors GPL, distribuables uniquement avec Nikto (COPYING)", "spec"),
 "sqlmapproject/sqlmap": ("GPL-2.0 ou ultérieure avec clarifications : exécuter sqlmap et analyser ses résultats = œuvre dérivée selon l'auteur ; licences alternatives payantes", "spec"),
 "celery/celery": ("BSD-3-Clause (texte)", "perm"),
 "rabbitmq/rabbitmq-server": ("MPL-2.0 (serveur et plugins de niveau 1) ; certains fichiers OCF en Apache-2.0", "weak"),
 "redis/redis": ("Redis ≥ 8 : RSALv2, SSPLv1 ou AGPLv3 au choix ; ≤ 7.2 : BSD-3-Clause", "spec"),
 "n8n-io/n8n": ("Sustainable Use License 1.0 : usage interne ou non commercial ; fichiers « .ee. » sous licence entreprise", "spec"),
 "rapid7/metasploit-framework": ("BSD-3-Clause (fichier COPYRIGHT)", "perm"),
 "mitre-attack/attack-stix-data": ("Licence MITRE : usage recherche, développement et commercial autorisé avec copyright et licence reproduits", "perm"),
 "BerriAI/litellm": ("MIT, sauf le répertoire litellm/enterprise (licence entreprise)", "perm"),
 "pgvector/pgvector": ("PostgreSQL License (texte)", "perm"),
 "postgres/postgres": ("PostgreSQL License (fichier COPYRIGHT)", "perm"),
 "mongodb/mongo": ("SSPL v1 (LICENSE-Community.txt), non reconnue comme open source par l'OSI", "spec"),
 "elastic/elasticsearch": ("Triple licence : AGPL-3.0 seule, SSPL v1 ou Elastic License 2.0 (certaines parties Apache-2.0)", "spec"),
 "hashicorp/terraform": ("BUSL 1.1 (concédant : IBM)", "spec"),
 "hashicorp/vault": ("BUSL 1.1 (concédant : IBM)", "spec"),
 "Syslifters/sysreptor": ("SysReptor Community License 1.1 (personnalisée)", "spec"),
 "1N3/Sn1per": ("EULA Sn1per Community Edition : interdit de créer un produit ou service à partir du code (clause 3) et de rebaptiser (clause 2)", "spec"),
 "CVEProject/cvelistV5": ("Aucun fichier de licence dans le dépôt : conditions d'utilisation CVE à lire", "spec"),
 "BuffaloWill/Serpico": ("Aucun fichier de licence lu ; dépôt archivé", "spec"),
}
def lic_class(spdx):
    s = spdx or ""
    if re.match(r"^(MIT|Apache-2\.0|BSD|ISC|Unlicense|CC0|PostgreSQL|0BSD)", s): return "perm"
    if s.startswith("MPL") or s.startswith("LGPL") or s.startswith("EPL"): return "weak"
    if s.startswith("AGPL"): return "agpl"
    if s.startswith("GPL"): return "gpl"
    if s.startswith("CC-BY"): return "content"
    return "spec"
LREAD = {"perm": "Permissive : intégrable commercialement en conservant les mentions",
         "weak": "Copyleft faible (au niveau du fichier ou de la bibliothèque) : à analyser selon l'usage",
         "gpl": "Copyleft : usage comme outil externe en général possible ; obligations en cas d'embarquement ou de redistribution",
         "agpl": "Copyleft réseau : ne pas embarquer ni modifier dans un service ; outil externe isolé seulement",
         "content": "Licence de contenu : partage à l'identique si le texte est réutilisé",
         "spec": "Conditions particulières : lecture attentive du texte et avis juridique avant usage"}
def licence(fn):
    r = R[fn]
    if fn in LIC: lab, cl = LIC[fn]
    else:
        lab = r["license_spdx"] or "NONE"; cl = lic_class(lab)
        if lab in ("NONE", "NOASSERTION"): lab = (r.get("license_name") or "non classée") + " (non classée par GitHub)"; cl = "spec"
    return lab, cl, LREAD[cl]

# ---------------- Activité (faits calculés à partir des relevés) ----------------
def days(s): return (T - datetime.date.fromisoformat(s[:10])).days if s else None
def nf(n): return f"{n:,}".replace(",", " ")
def maint(r):
    c90, c365, p90 = r.get("commits_90d"), r.get("commits_365d"), r.get("prs_merged_90d")
    cands = [x for x in (r.get("last_commit"), r.get("last_pr_merged")) if x]
    last = max(cands) if cands else None; dl = days(last); dp = days(r["pushed_at"])
    if r["archived"]: return "Archivé (lecture seule)", dl
    if c90 and c90 > 0:
        if dl is not None and dl <= 30 and c90 >= 30: return f"Très actif ({nf(c90)} commits en 90 j)", dl
        if c90 >= 10: return f"Actif ({nf(c90)} commits en 90 j)", dl
        return f"Actif, cadence faible ({c90} commit(s) en 90 j)", dl
    if c90 == 0:
        if p90 and p90 > 0 and dl is not None and dl <= 90: return f"Actif d'après les PR fusionnées ({p90} en 90 j) ; commits non retrouvés par la recherche", dl
        if dl is not None and dl <= 365: return f"Faible : aucun commit en 90 j, dernier il y a {dl} j", dl
        if dp is not None and dp <= 90: return f"Indéterminé : push il y a {dp} j mais aucun commit retrouvé sur 365 j", dp
        return f"Inactif : aucun commit retrouvé sur 365 j, dernier push il y a {dp} j", dp
    return "Indéterminé", dl
def last_act(r):
    p = []
    if r.get("last_commit"): p.append(f"dernier commit (branche par défaut) {r['last_commit'][:10]} (il y a {days(r['last_commit'])} j)")
    if r.get("last_pr_merged"): p.append(f"dernière PR fusionnée {r['last_pr_merged'][:10]}")
    p.append(f"dernier push toutes branches {r['pushed_at'][:10]} (il y a {days(r['pushed_at'])} j)")
    return " ; ".join(p)


VERDICT_OVERRIDE = {
 "cisagov/vulnrichment": "Intégrer (données)", "CVEProject/cvelistV5": "Adopter (données)", "mitre-attack/attack-stix-data": "Adopter (données)",
 "projectdiscovery/nuclei-templates": "Adopter (contenu tiers à auditer)", "censys/censys-sdk-python": "Intégrer (bibliothèque)",
 "anthropics/anthropic-sdk-python": "Intégrer (bibliothèque)", "openai/openai-python": "Intégrer (bibliothèque)", "googleapis/python-genai": "Intégrer (bibliothèque)",
 "celery/celery": "Intégrer (bibliothèque et workers, option MVP)", "rabbitmq/rabbitmq-server": "Intégrer (service, si Celery)", "redis/redis": "Intégrer (service, après revue de licence)",
 "ollama/ollama": "Intégrer (service local optionnel)", "kubernetes/kubernetes": "Intégrer (exploitation, phase 2 ou 3)", "ansible/ansible": "Intégrer (outil d'exploitation)",
 "grafana/grafana": "Intégrer (usage interne seulement, AGPL)", "getsops/sops": "Intégrer (outil d'exploitation)", "opensearch-project/OpenSearch": "Intégrer (service, phase 3)",
 "juice-shop/juice-shop": "Intégrer (cible de test du laboratoire)", "OWASP/wstg": "Étudier (référentiel)", "nmap/nmap": "Intégrer (outil externe, Nmap de l'opérateur, voir licence)",
 "greenbone/gvmd": "Intégrer (service isolé, AGPL)", "robertdavidgraham/masscan": "Intégrer (outil externe isolé, AGPL, débit plafonné)",
}
VERDICT = {"adopter": "Adopter", "integrer": "Intégrer (outil externe isolé)", "etudier": "Étudier (inspiration)", "surveiller": "Surveiller ou écarter"}

# ---------------- Ressources hors GitHub ----------------
NG = [
 dict(cat="A", nom="Shodan", url="https://www.shodan.io", type="Service commercial : moteur de recherche d'appareils exposés et API",
      verifie="Non vérifié en ligne dans cette passe (formules, quotas et conditions d'usage à consulter chez l'éditeur). Le SDK Python public (achillean/shodan-python) est sans activité depuis le 2024-08-05 d'après nos relevés.",
      analyse="Découverte passive très utilisée ; données soumises aux conditions du fournisseur. À brancher via un connecteur isolé, avec quotas et journalisation des requêtes.", verdict="Intégrer (service externe)"),
 dict(cat="A", nom="Censys (Plateforme et API)", url="https://censys.com", type="Service commercial : données d'exposition Internet et API",
      verifie="Le README du SDK historique indique que les API Search v1 et v2 seront dépréciées au profit de la nouvelle Plateforme Censys, avec un nouveau SDK Python et un CLI (cencli) ; les API ASM de l'ancienne bibliothèque ne sont pas dépréciées. Dépôts vérifiés : censys/censys-sdk-python (MIT) et censys/cencli (Apache-2.0).",
      analyse="Concevoir le connecteur sur la nouvelle Plateforme ; formules et quotas à confirmer chez l'éditeur.", verdict="Intégrer (service externe)"),
 dict(cat="D", nom="Burp Suite (PortSwigger)", url="https://portswigger.net/burp", type="Produit commercial : tests et scans de sécurité web",
      verifie="La page officielle propose les éditions Community (« Free, no license needed »), Professional, Burp AT et Burp Suite DAST ; les prix et conditions de licence détaillées n'y figurent pas. L'API d'extensions Montoya est publique mais sous la licence Burp Suite Professional (texte du dépôt PortSwigger/burp-extensions-montoya-api).",
      analyse="Référence des testeurs ; automatisation et licences à examiner édition par édition ; non redistribuable.", verdict="Surveiller (poste du testeur, pas une brique)"),
 dict(cat="C", nom="Nessus (Tenable)", url="https://www.tenable.com/products/nessus", type="Produit commercial : scanner de vulnérabilités",
      verifie="La page officielle consultée mentionne les éditions Nessus Professional et Nessus Expert ; elle ne donne pas les limites d'une édition gratuite (aucune limite n'est affirmée ici).",
      analyse="Standard du marché pour comparaison ; intégration par API selon l'édition ; licence propriétaire.", verdict="Surveiller (comparaison, connecteur éventuel)"),
 dict(cat="C", nom="NVD, API du NIST", url="https://nvd.nist.gov/developers/start-here", type="Données publiques : base nationale de vulnérabilités",
      verifie="Clé d'API passée dans l'en-tête apiKey ; sans clé : 5 requêtes par fenêtre glissante de 30 s ; avec clé : 50 requêtes par 30 s ; la clé est liée à une adresse e-mail ; publications du NIST dans le domaine public (titre 17 du Code des États-Unis) ; mention recommandée : « This product uses data from the NVD API but is not endorsed or certified by the NVD. » ; information sur les versions de l'API absente de la page.",
      analyse="Source de scores et de correspondances CPE ; prévoir une copie locale et une file respectant les limites de débit.", verdict="Adopter"),
 dict(cat="C", nom="CISA KEV (Known Exploited Vulnerabilities)", url="https://www.cisa.gov/known-exploited-vulnerabilities-catalog", type="Données publiques : vulnérabilités exploitées dans la nature",
      verifie="Catalogue « source faisant autorité » des vulnérabilités exploitées, destiné à alimenter la priorisation ; téléchargeable en CSV et JSON ; la page renvoie à un lien « License » dont le texte n'apparaît pas dans le contenu lu.",
      analyse="Signal de priorisation fort et simple à ingérer ; à combiner avec EPSS.", verdict="Adopter"),
 dict(cat="C", nom="FIRST EPSS", url="https://www.first.org/epss/", type="Données publiques : probabilité d'exploitation",
      verifie="Modèle d'apprentissage estimant la probabilité qu'une CVE publiée soit exploitée dans les 30 jours ; score de 0 à 1 avec percentiles publié chaque jour pour chaque CVE ; accessible librement en CSV, par API et sur un dépôt GitHub ; conditions de licence absentes de la page lue.",
      analyse="Complète CVSS (gravité) par la probabilité d'exploitation ; ingestion quotidienne.", verdict="Adopter"),
 dict(cat="F", nom="MITRE ATT&CK (base de connaissances)", url="https://attack.mitre.org", type="Référentiel public",
      verifie="Le README du dépôt attack-stix-data décrit ATT&CK comme une base de connaissances mondialement accessible de tactiques et techniques d'adversaires fondée sur des observations réelles ; la licence MITRE autorise l'usage recherche, développement et commercial avec reproduction du copyright et de la licence (texte lu).",
      analyse="Référentiel commun du moteur de corrélation, des rapports et de la couverture de détection.", verdict="Adopter"),
 dict(cat="G", nom="API OpenAI", url="https://platform.openai.com", type="Service commercial : API de modèles de langage",
      verifie="Non vérifié en ligne dans cette passe (tarifs, rétention des données, conditions). SDK officiel vérifié : openai/openai-python (Apache-2.0).",
      analyse="À valider contractuellement : confidentialité des données envoyées, localisation, rétention, usage pour l'entraînement.", verdict="Intégrer (service externe, derrière une passerelle)"),
 dict(cat="G", nom="API Claude (Anthropic)", url="https://docs.anthropic.com", type="Service commercial : API de modèles de langage",
      verifie="Non vérifié en ligne dans cette passe (tarifs, rétention des données, conditions). SDK officiel vérifié : anthropics/anthropic-sdk-python (Apache-2.0).",
      analyse="Mêmes points contractuels que pour les autres fournisseurs ; interchangeable via la passerelle de modèles.", verdict="Intégrer (service externe, derrière une passerelle)"),
 dict(cat="G", nom="API Gemini (Google)", url="https://ai.google.dev", type="Service commercial : API de modèles de langage",
      verifie="Non vérifié en ligne dans cette passe (tarifs, rétention des données, conditions). SDK officiel vérifié : googleapis/python-genai (Apache-2.0).",
      analyse="Mêmes points contractuels ; utile pour comparer la qualité des analyses.", verdict="Intégrer (service externe, derrière une passerelle)"),
 dict(cat="I", nom="GitLab CI/CD", url="https://docs.gitlab.com/ci/", type="Service ou logiciel : intégration et livraison continues",
      verifie="Non vérifié en ligne dans cette passe.", analyse="À choisir selon l'hébergeur du code ; mêmes exigences DevSecOps (analyse des dépendances, SBOM, signature, secrets).", verdict="Surveiller (choix lié à l'hébergement du code)"),
 dict(cat="I", nom="GitHub Actions", url="https://docs.github.com/actions", type="Service : intégration et livraison continues",
      verifie="Non vérifié en ligne dans cette passe.", analyse="Naturel si le code est sur GitHub ; épingler les actions par empreinte et limiter les permissions du jeton.", verdict="Surveiller (choix lié à l'hébergement du code)"),
 dict(cat="L", nom="ProjectDiscovery (écosystème)", url="https://github.com/projectdiscovery", type="Organisation GitHub : suite d'outils Go de reconnaissance et de détection",
      verifie="Dépôts vérifiés dans ce catalogue : subfinder, httpx, katana, naabu, nuclei, nuclei-templates, vulnx, uncover ; tous sous licence MIT d'après l'API GitHub, avec une activité récente mesurée (voir les fiches). L'offre commerciale éventuelle de l'organisation n'a pas été étudiée.",
      analyse="Chaîne cohérente (subfinder, httpx, katana, naabu, nuclei) à sortie JSON chaînable par flux : candidate au cœur des moteurs de reconnaissance et de vulnérabilités.", verdict="Adopter"),
]

# ---------------- Candidats vérifiés non retenus ----------------
REASON = {
 "tomnomnom/assetfinder": None,
 "vulnersCom/nmap-vulners": "Script NSE tiers ; fonction recoupée par nuclei et par la corrélation CVE interne.",
 "zmap/zmap": "Scan à l'échelle d'Internet orienté recherche ; hors périmètre d'un MVP.",
 "zmap/zgrab2": "Sondage applicatif à grande échelle ; à reconsidérer en phase 3 (licence Apache-2.0 avec composants Go et BoringSSL sous leurs licences).",
 "projectdiscovery/dnsx": "Complément de l'écosystème ProjectDiscovery, à ajouter selon les besoins.",
 "projectdiscovery/asnmap": "Complément de l'écosystème ProjectDiscovery, à ajouter selon les besoins.",
 "projectdiscovery/tlsx": "Complément de l'écosystème ProjectDiscovery, à ajouter selon les besoins (recoupe testssl.sh).",
 "projectdiscovery/cdncheck": "Complément de l'écosystème ProjectDiscovery, à ajouter selon les besoins.",
 "projectdiscovery/wappalyzergo": "Bibliothèque de détection de technologies, déjà utilisée par httpx.",
 "projectdiscovery/interactsh": "Détection d'interactions hors bande : utile aux tests applicatifs, phase 2.",
 "lanmaster53/recon-ng": "Recoupe theHarvester et BBOT ; très faible activité sur la branche par défaut.",
 "blechschmidt/massdns": "Résolveur DNS massif, usage de niche.",
 "achillean/shodan-python": "SDK sans activité depuis 2024 ; licence non reconnue par GitHub.",
 "urbanadventurer/WhatWeb": "Aucun commit récent ; fonction recoupée par httpx.",
 "lissy93/web-check": "Outil web d'analyse de site (MIT, très actif) : utile en démonstration, pas une brique de plateforme.",
 "censys/censys-python": "SDK historique : API Search v1/v2 annoncées comme dépréciées (README) ; remplacé par censys-sdk-python.",
 "censys/cencli": "CLI officiel de la Plateforme Censys ; à considérer avec le SDK.",
 "natlas/natlas": "Aucun commit récent sur la branche par défaut (dernier il y a 271 jours).",
 "PhonePe/mantis": "Aucune activité récente (dernier push il y a plus de 140 jours).",
 "yyhuni/xingrin": "Le README annonce un successeur (yyhuni/lunafox, jeune, 73 étoiles) : projet en transition.",
 "yyhuni/lunafox": "Dépôt créé le 2026-08-29 ; 73 étoiles ; licence GPL-3.0-only pour le runtime et le moteur d'après son texte : trop récent pour un choix.",
 "cloudquery/cloudquery": "Inventaire d'actifs cloud (MPL-2.0, très actif) : hors périmètre initial, à étudier pour la phase 3.",
 "projectdiscovery/vulnx": None,
 "greenbone/gsa": "Interface web de Greenbone (AGPL-3.0) : non nécessaire si on pilote gvmd par API.",
 "anchore/grype": "Recoupe trivy.", "google/osv-scanner": "Analyse de dépendances (Apache-2.0) : à ajouter à la chaîne DevSecOps interne, recoupe trivy.",
 "google/osv.dev": "Base et service de triage OSV : source de données, pas une brique.",
 "bridgecrewio/checkov": "Analyse d'infrastructure as code : module cloud futur.",
 "nccgroup/ScoutSuite": "Aucun commit retrouvé sur 365 jours (dernier push il y a 432 jours).",
 "future-architect/vuls": "Scanner sans agent pour systèmes Linux (GPL-3.0) : hors cœur de reconnaissance externe.",
 "opencve/opencve": "Plateforme d'intelligence CVE : licence non reconnue par GitHub, recoupe notre corrélation interne.",
 "jeremylong/DependencyCheck": "Ancien emplacement archivé : le README annonce le déménagement vers dependency-check/DependencyCheck (mesuré le 2026-11-29 : 7 797 étoiles, Apache-2.0, non archivé, dernier commit 2026-11-29). Candidat pertinent (analyse de composition logicielle) à évaluer dans une passe ultérieure ; non retenu dans ce catalogue faute de fiche complète.", "DependencyTrack/dependency-track": "Gestion de SBOM (Apache-2.0, très actif) : utile à la chaîne DevSecOps interne.",
 "RedHatProductSecurity/cvss": "Bibliothèque de calcul CVSS (LGPL-3.0) sans activité depuis 482 jours.",
 "prowler-cloud/prowler": "Audit de sécurité cloud (Apache-2.0, très actif) : module cloud des phases 3 et 4.",
 "OJ/gobuster": "Recoupe ffuf ; dernier commit il y a plus de 300 jours.", "epi052/feroxbuster": "Recoupe ffuf.",
 "wpscanteam/wpscan": "Sa licence exige une licence commerciale pour tout usage de commercialisation (texte lu).",
 "andresriancho/w3af": "Aucune activité depuis plus de trois ans.", "OWASP/ASVS": "Référentiel d'exigences (CC-BY-SA-4.0) : à utiliser pour le plan de test.",
 "OWASP/crAPI": "Application d'API volontairement vulnérable : cible de test complémentaire de Juice Shop.",
 "PortSwigger/burp-extensions-montoya-api": "Licence Burp Suite Professional : non redistribuable.",
 "dagster-io/dagster": "Orchestrateur de données (Apache-2.0) : recoupe Prefect et Airflow.", "argoproj/argo-workflows": "Workflows Kubernetes natifs (Apache-2.0) : recoupe Temporal.",
 "hatchet-dev/hatchet": "Files de tâches durables (MIT) : alternative à étudier face à Temporal.", "hibiken/asynq": "File de tâches Go sur Redis : alternative légère.",
 "nats-io/nats-server": "Messagerie (Apache-2.0) : à considérer si l'architecture devient événementielle.", "riverqueue/river": "File de tâches Go sur PostgreSQL (MPL-2.0) : alternative minimaliste.",
 "valkey-io/valkey": "Fork BSD-3-Clause de Redis : alternative de licence, à préférer si Redis 8 pose problème.",
 "mitre-attack/attack-navigator": "Visualisation de la couverture ATT&CK : utile au reporting.", "mitre-attack/mitreattack-python": "Bibliothèque de manipulation des données ATT&CK.",
 "pydantic/pydantic-ai": "Framework d'agents Python (MIT) : alternative à LangGraph.", "langfuse/langfuse": "Observabilité LLM : cœur MIT avec répertoires entreprise sous licence séparée (texte lu).",
 "promptfoo/promptfoo": "Évaluation et red teaming de prompts (MIT) : utile à l'assurance qualité de l'analyste IA.", "NVIDIA/garak": "Scanner de vulnérabilités de LLM (Apache-2.0) : utile pour tester l'analyste IA.",
 "Azure/PyRIT": "Ancien emplacement archivé : le README annonce le déménagement vers microsoft/PyRIT (mesuré le 2026-11-29 : 5 184 étoiles, MIT, non archivé, 1 304 commits depuis le 2026-08-31). Candidat pertinent (évaluation de risques des systèmes d'IA générative) à évaluer dans une passe ultérieure ; non retenu dans ce catalogue faute de fiche complète.", "ipa-lab/hackingBuddyGPT": "Agent offensif de recherche, peu actif.",
 "0x4m4/hexstrike-ai": "Serveur MCP d'outils offensifs pour agents IA : popularité forte mais dépôt jeune et usage offensif ; non recommandé.",
 "GH05TCREW/pentestagent": "Agent offensif autonome : non recommandé sans garde-fous de périmètre démontrés.",
 "modelcontextprotocol/modelcontextprotocol": "Spécification du protocole MCP : à suivre pour les connecteurs d'outils.", "modelcontextprotocol/python-sdk": "SDK MCP : à évaluer pour exposer les outils à l'analyste IA.",
 "timescale/timescaledb": "Extension de séries temporelles de PostgreSQL : inutile avant des volumes élevés.", "neo4j/neo4j": "Base de graphes (GPL-3.0) : à étudier pour les relations d'actifs.",
 "apache/age": "Extension graphe pour PostgreSQL : à étudier.", "ClickHouse/ClickHouse": "Analytique à très grande échelle : phase 4 éventuelle.",
 "falcosecurity/falco": "Détection d'exécution pour conteneurs : durcissement de la plateforme, phase 4.",
 "apache/casbin": "Bibliothèque d'autorisation : recoupe OPA ; le dépôt a changé d'organisation (casbin/casbin vers apache/casbin).",
 "cedar-policy/cedar": "Langage de politiques d'autorisation : alternative sérieuse à OPA, à comparer.", "ory/kratos": "Aucun commit retrouvé sur 90 jours, dernier il y a 123 jours.",
 "zitadel/zitadel": "Gestion d'identité (AGPL-3.0) : alternative à Keycloak, licence plus contraignante.", "kata-containers/kata-containers": "Conteneurs en micro-VM : alternative à Firecracker.",
 "ossf/scorecard": "Évaluation de la santé des dépendances : utile pour valider les choix de ce catalogue.", "sigstore/cosign": "Signature d'images : chaîne de livraison.", "anchore/syft": "Génération de SBOM : chaîne de livraison.",
 "wazuh/wazuh": "Plateforme SIEM/XDR : côté défense ; licence multiple à lire.", "OpenCTI-Platform/opencti": "Plateforme de threat intelligence : licence communautaire Apache-2.0 et édition entreprise distincte.",
 "MISP/MISP": "Partage d'indicateurs (AGPL-3.0).", "TheHive-Project/TheHive": "Dépôt archivé : le README annonce la fin de distribution publique des versions 3 et 4 (plus maintenues) ; la génération actuelle du produit n'est pas diffusée par ce dépôt.", "gotenberg/gotenberg": "Service PDF (MIT) : alternative à WeasyPrint.",
}

# ---------------- Construction des enregistrements ----------------
def record(fn, cat):
    r = R[fn]; a = N[fn]; m, _ = maint(r); lab, cl, lread = licence(fn)
    return {"id": fn, "categorie": CAT[cat], "cat": cat, "nom": fn.split("/")[1], "full_name": fn, "url": r["url"], "description": (r["description"] or "").strip(),
            "langage": r["language"] or "-", "architecture": a["arch"], "fonctionnalites": a["feat"], "maintenance": m, "derniere_activite": last_act(r), "licence": lab, "licence_classe": cl,
            "licence_lecture": lread, "integration": a["integ"], "dependances": a["deps"], "avantages": a["pros"], "limites": a["cons"], "interet": a["interest"], "verdict": VERDICT_OVERRIDE.get(fn, VERDICT[a["tier"]]), "tier": a["tier"],
            "role": a["role"], "etoiles": r["stars"], "commits_90j": r.get("commits_90d"), "dernier_commit": (r.get("last_commit") or "")[:10], "dernier_push": r["pushed_at"][:10], "archive": r["archived"],
            "cree_le": r["created_at"][:10], "date_verification": VER}
RECS = [record(fn, c) for c in ORDER for fn in SEL.get(c, [])]
sel_names = {x["id"] for x in RECS}

# Les enregistrements sont écrits pour être relus : garde-fous de cohérence avant écriture
for x in RECS:
    if x["archive"]: assert "Archivé" in x["maintenance"], x["id"]
    if x["licence_classe"] == "agpl" and "AGPL" not in x["licence"] and x["id"] not in LIC: raise SystemExit("incohérence licence " + x["id"])
json.dump({"verifie_le": VER, "total_github": len(RECS), "ressources": RECS, "hors_github": NG}, open(f"{OUT}/catalogue.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
with open(f"{OUT}/catalogue.csv", "w", encoding="utf-8-sig", newline="") as f:
    cols = ["id", "categorie", "nom", "url", "description", "langage", "architecture", "fonctionnalites", "maintenance", "derniere_activite", "licence", "licence_lecture", "integration", "dependances", "avantages", "limites", "interet", "verdict", "etoiles", "commits_90j", "dernier_commit", "dernier_push", "archive", "cree_le", "date_verification"]
    w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore", delimiter=";"); w.writeheader()
    for x in RECS: w.writerow(x)
    for g in NG: w.writerow({"id": g["nom"], "categorie": CAT[g["cat"]], "nom": g["nom"], "url": g["url"], "description": g["type"], "fonctionnalites": g["verifie"], "limites": "", "interet": g["analyse"], "verdict": g["verdict"], "date_verification": VER})
# candidats non retenus
others = [fn for fn in R if fn not in sel_names]
with open(f"{OUT}/candidats-verifies-non-retenus.csv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f, delimiter=";"); w.writerow(["depot", "etoiles", "langage", "licence_github", "maintenance", "dernier_push", "archive", "raison_du_non_retenu", "date_verification"])
    for fn in sorted(others):
        r = R[fn]; m, _ = maint(r)
        w.writerow([fn, r["stars"], r["language"] or "-", r["license_spdx"] or "NONE", m, r["pushed_at"][:10], r["archived"], REASON.get(fn) or "Hors sélection : redondant ou secondaire pour le périmètre ; données conservées.", VER])

# ---------------- Statistiques ----------------
from collections import Counter
cl = Counter(x["licence_classe"] for x in RECS); mt = Counter(x["maintenance"].split(" (")[0].split(" :")[0].split(",")[0] for x in RECS)
nact = sum(1 for x in RECS if x["maintenance"].startswith(("Très actif", "Actif")))
STAT = dict(total_github=len(RECS), hors_github=len(NG), total=len(RECS) + len(NG), cand=len(R), classes=dict(cl), maint=dict(mt), actifs=nact)
json.dump(STAT, open("stats.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps(STAT, ensure_ascii=False))
json.dump({"RECS": RECS, "NG": NG, "others": others, "CAT": CAT, "ORDER": ORDER, "REASON": REASON, "STAT": STAT}, open("build.json", "w", encoding="utf-8"), ensure_ascii=False)
