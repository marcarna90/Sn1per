# -*- coding: utf-8 -*-
import json, datetime, os, re, shutil
_B = json.load(open("build.json", encoding="utf-8"))
RECS, NG, others, CAT, ORDER, REASON, STAT = (_B[k] for k in ("RECS", "NG", "others", "CAT", "ORDER", "REASON", "STAT"))
DATA = json.load(open("verified.json", encoding="utf-8")); R = DATA["repos"]; VER = DATA["fetched_at"][:10]
OUT = "/home/user/Sn1per/docs/plateforme-cybersec"
T = datetime.date(2026, 11, 29)
by = {x["id"]: x for x in RECS}
def esc(s): return str(s).replace("|", "\\|").replace("\n", " ")

SHORT = {"nmap/nmap": "NPSL 0.95", "sullo/nikto": "GPL-3.0 + restrictions (données)", "sqlmapproject/sqlmap": "GPL-2.0+ + clarifications", "redis/redis": "RSALv2 / SSPLv1 / AGPLv3 (≥ 8)",
         "n8n-io/n8n": "Sustainable Use License", "mongodb/mongo": "SSPL v1", "elastic/elasticsearch": "AGPL / SSPL / ELv2", "hashicorp/terraform": "BUSL 1.1", "hashicorp/vault": "BUSL 1.1",
         "Syslifters/sysreptor": "SysReptor Community License", "1N3/Sn1per": "EULA Sn1per (interdit tout produit)", "CVEProject/cvelistV5": "Aucune déclarée", "BuffaloWill/Serpico": "Aucune lue (archivé)",
         "owasp-amass/amass": "Apache-2.0", "celery/celery": "BSD-3-Clause", "rabbitmq/rabbitmq-server": "MPL-2.0 (+ Apache-2.0)", "rapid7/metasploit-framework": "BSD-3-Clause",
         "mitre-attack/attack-stix-data": "Licence MITRE (usage commercial permis)", "BerriAI/litellm": "MIT (+ dossier enterprise)", "pgvector/pgvector": "PostgreSQL License", "postgres/postgres": "PostgreSQL License"}
def lic_short(x): return SHORT.get(x["id"], x["licence"].split(" (")[0])
def when(x):
    if x["dernier_commit"]: return x["dernier_commit"]
    return x["dernier_push"] + " (push)"
def stars(n): return f"{n:,}".replace(",", " ")

# ---------- chiffres calculés ----------
cls = STAT["classes"]; mt = {}
for x in RECS:
    k = "Très actif" if x["maintenance"].startswith("Très actif") else "Actif (cadence normale ou faible)" if x["maintenance"].startswith("Actif,") or x["maintenance"].startswith("Actif (") else "Actif d'après les PR fusionnées" if x["maintenance"].startswith("Actif d'") else "Faible" if x["maintenance"].startswith("Faible") else "Inactif" if x["maintenance"].startswith("Inactif") else "Archivé" if x["maintenance"].startswith("Archivé") else "Indéterminé"
    mt.setdefault(k, []).append(x["id"])
n_total = STAT["total"]; n_gh = STAT["total_github"]; n_ng = STAT["hors_github"]

L = []
A = L.append
A("# Livrable 1 : catalogue des ressources technologiques\n")
A("**Plateforme de cybersécurité automatisée, étape de cartographie (avant toute conception d'architecture).**  ")
A(f"Données vérifiées le **{VER}**. Ce document ne contient aucun code ; il prépare les livrables suivants (matrice comparative, architecture, stack).\n")
A("## En bref\n")
A(f"- **{n_total} ressources** cataloguées : **{n_gh} projets GitHub** mesurés à la source et **{n_ng} ressources hors GitHub** (services, API, données publiques), choisies parmi **{STAT['cand']} dépôts candidats vérifiés** (les non retenus restent dans `candidats-verifies-non-retenus.csv` avec leur raison).")
act = len(mt.get("Très actif", [])) + len(mt.get("Actif (cadence normale ou faible)", []))
A(f"- **Maintenance** : sur les {n_gh} projets, {len(mt.get('Très actif', []))} sont très actifs et {len(mt.get('Actif (cadence normale ou faible)', []))} actifs ({act} au total), {len(mt.get('Actif d' + chr(39) + 'après les PR fusionnées', []))} actifs d'après leurs PR fusionnées, {len(mt.get('Faible', []))} à faible activité, {len(mt.get('Inactif', []))} inactifs et {len(mt.get('Archivé', []))} archivé.")
A(f"- **Licences** (lues dans les fichiers, pas seulement dans les métadonnées) : {cls.get('perm', 0)} permissives, {cls.get('weak', 0)} à copyleft faible, {cls.get('gpl', 0)} GPL, {cls.get('agpl', 0)} AGPL, {cls.get('spec', 0)} à conditions particulières, {cls.get('content', 0)} licence de contenu. **Les licences sont le principal risque du projet** (§2).")
A("- **Trois constats qui changent la conception** : (1) la licence de Sn1per interdit de créer un produit ou service à partir de son code ; (2) les licences de Nmap et de sqlmap qualifient d'« œuvre dérivée » une application conçue pour exécuter l'outil et analyser ses résultats ; (3) plusieurs briques courantes ne sont plus sous licence ouverte standard (Redis ≥ 8, n8n, MongoDB, Elasticsearch, Terraform, Vault).")
A("- **Rien n'est recommandé pour sa seule popularité** : les agents IA offensifs autonomes les plus étoilés sont des dépôts récents que je ne recommande pas (§2.7).\n")
A("## 1. Méthode et niveau de preuve\n")
A("Trois niveaux sont distingués partout, comme demandé :\n")
A("| Niveau | Contenu | Source |\n|---|---|---|")
A(f"| **Fait vérifié** | URL, description, langage, étoiles, dates, licence, activité (commits sur 90 jours, dernier commit, PR fusionnées), archivage | API de recherche GitHub interrogée le {VER} ; texte des fichiers de licence et des README lus en brut ; pages officielles pour les ressources hors GitHub |")
A("| **Analyse** | Architecture, fonctionnalités, dépendances, intégration, avantages, limites | README lus + connaissances générales ; **non vérifiée ligne à ligne** ; à confirmer par un prototype avant décision |")
A("| **Recommandation** | Verdict (adopter, intégrer, étudier, surveiller), intérêt stratégique | Jugement de l'équipe, **à discuter** ; la présélection du §5 est provisoire |\n")
A("**Règles de calcul de la maintenance** (appliquées automatiquement) : *très actif* = au moins 30 commits en 90 jours et dernier commit sous 30 jours ; *actif* = au moins un commit en 90 jours (cadence faible sous 10) ; *faible* = aucun commit en 90 jours mais un dans l'année ; *inactif* = aucun commit retrouvé en 365 jours ; *archivé* = dépôt en lecture seule. Les commits sont ceux de la **branche par défaut** ; le « dernier push » (toutes branches) est donné à part car il surestime parfois l'activité (exemple vérifié : Amass, push le 2026-11-29, dernier commit de branche par défaut le 2026-10-25).\n")
A("**Langage** : c'est le langage dominant détecté par GitHub, pas toujours la pile réelle (exemple : reNgine apparaît en « HTML » ; nuclei-templates en « JavaScript » alors qu'il s'agit surtout de modèles YAML).\n")
A("**Limites de la vérification** : (a) la recherche de commits GitHub ne retrouve pas tous les dépôts : pour reNgine et Nikto, j'ai recoupé avec les pull requests fusionnées ; (b) `github.com` n'était pas joignable depuis mon environnement (je n'ai donc pas consulté les pages de releases, issues ni wikis) ; (c) les prix et quotas des services commerciaux n'ont pas été vérifiés, sauf indication contraire ; (d) la lecture des licences est **indicative et ne constitue pas un avis juridique**.\n")
A("## 2. Constats transverses\n")
A("*Les citations de licences sont des traductions libres des textes anglais, sauf celles laissées en anglais ; elles ne remplacent pas la lecture des textes originaux.*\n")
A("### 2.1 Licence de Sn1per : s'inspirer des fonctions, jamais du code\n")
A("Le fichier `LICENSE.md` du dépôt (lu localement) impose notamment : (2) *« You may not rename or rebrand the Project »* ; (3) *« You agree not to create any product or service from any part of the Code from this Project, paid or free »* ; (4) ne pas re-licencier le code. **Conséquence** : pas de réutilisation de code, de scripts ni de marque ; une approche « salle blanche » à partir des fonctions publiques est indispensable. Sn1per reste utile comme référence fonctionnelle (30 modes, intégrations annoncées).\n")
A("### 2.2 Nmap : ne pas l'embarquer dans le produit sans licence OEM\n")
A("La NPSL 0.95 (texte lu) est décrite comme *basée sur la GPLv2 mais incompatible avec elle*. Elle considère comme œuvre dérivée un logiciel qui *« intègre du code »*, *« lit ou inclut les fichiers de données (nmap-os-db, nmap-service-probes) »*, *« est conçu spécifiquement pour exécuter Nmap et analyser ses résultats »* ou *« inclut Nmap dans un installateur exécutable propriétaire »*. Elle précise toutefois que les logiciels qui analysent des résultats fournis par un utilisateur ou exécutent un Nmap **déjà installé par l'utilisateur** ne sont pas liés par cette définition dans la mesure où le droit d'auteur le permet. Elle renvoie les entreprises qui incorporent Nmap dans leurs produits vers l'offre **Nmap OEM**. **Conséquence** : n'exécuter que le Nmap installé par l'opérateur et ne jamais le livrer dans nos images, ou acheter la licence OEM ; avis juridique requis.\n")
A("### 2.3 sqlmap : l'orchestration automatique tombe dans sa définition d'œuvre dérivée\n")
A("Sa licence (GPL-2.0 ou ultérieure *avec clarifications*) énumère comme œuvre dérivée toute application qui *« exécute sqlmap et analyse les résultats »* (par opposition aux simples menus d'exécution qui affichent la sortie brute) et indique vendre des licences alternatives. **Conséquence** : exclure sqlmap du pipeline automatique, ou négocier une licence commerciale. C'est aussi une fonction d'exploitation, donc soumise à validation humaine de toute façon.\n")
A("### 2.4 Nikto, WPScan : restrictions sur les données et l'usage commercial\n")
A("Nikto : code sous GPL-3.0, mais les fichiers de base de données *ne sont pas sous GPL* et ne peuvent être distribués qu'avec le paquet officiel, pour Nikto seulement ; l'auteur publie une politique d'usage commercial. WPScan (non retenu) : sa licence exige une licence commerciale pour *« les cas qui incluent la commercialisation »*.\n")
A(f"### 2.5 Copyleft réseau : quatre projets retenus sont sous AGPL-3.0\n")
agpl = [x["nom"] for x in RECS if x["licence_classe"] == "agpl" or x["id"] == "redis/redis"]
A("Masscan, BBOT, gvmd (Greenbone) et Grafana sont sous AGPL-3.0 (Redis ≥ 8 l'offre aussi parmi ses options). **Conséquence** : les exécuter comme processus ou services séparés, sans les modifier ni les intégrer à notre code ; pas d'embarquement dans un produit livré.\n")
A("### 2.6 Briques « open source » qui ne le sont plus au sens standard\n")
A("| Brique | Licence lue | Alternative vérifiée |\n|---|---|---|")
A("| Redis ≥ 8 | RSALv2, SSPLv1 ou AGPLv3 au choix ; ≤ 7.2 en BSD-3-Clause | Valkey, fork BSD-3-Clause (README : forké juste avant le changement de licence) |")
A("| Terraform | BUSL 1.1, concédant IBM | OpenTofu, MPL-2.0 |")
A("| Vault | BUSL 1.1, concédant IBM | OpenBao, MPL-2.0 |")
A("| MongoDB (serveur) | SSPL v1 | PostgreSQL (licence PostgreSQL) avec JSONB |")
A("| Elasticsearch | AGPL-3.0 seule, SSPL v1 ou Elastic License 2.0 | OpenSearch, Apache-2.0 |")
A("| n8n | Sustainable Use License : usage interne ou non commercial, distribution gratuite non commerciale seulement | aucune alternative retenue : exclure du produit |")
A("| LiteLLM, SysReptor | cœur MIT + répertoire « enterprise » ; licence communautaire personnalisée | à valider juridiquement |\n")
A("### 2.7 La popularité n'est pas un critère de confiance\n")
A("La découverte par sujets GitHub fait remonter des **agents IA de pentest autonomes à très forte popularité**. Relevé du " + VER + " : `BaaRai/ARTEX`, créé le 2026-10-08 (soit environ sept semaines) et déjà à 25 308 étoiles, AGPL-3.0 ; `oritera/Cairn`, créé le 2026-04-19, 6 197 étoiles, AGPL-3.0 ; `0x4m4/hexstrike-ai`, créé le 2025-07-10, 13 991 étoiles, MIT, dernier commit il y a 118 jours ; `GH05TCREW/pentestagent`, créé le 2025-05-15, 3 351 étoiles. Le dépôt `ThreatDefence/agentic-attack-detections` (créé le 2026-11-20) décrit des règles de détection et des IOC pour des frameworks d'attaque par agents IA, dont ARTEX, Cairn et HexStrike (description GitHub). Une telle croissance en quelques semaines n'est pas une preuve de qualité. Je **n'ai pas audité ces projets** et je ne les recommande pas : un outil offensif populaire et récent est aussi un risque de chaîne d'approvisionnement. PentestGPT (créé le 2023-02-27), seul agent retenu à titre d'étude, n'a pas eu de commit depuis 138 jours.\n")
A("### 2.8 Projets en transition ou déplacés (vérifié)\n")
for s in ["Caldera est désormais hébergé sous `apache/caldera` (liens du README), toujours décrit comme projet de recherche actif du MITRE.",
          "ZAP : le README affiche « The Zed Attack Proxy (ZAP) by Checkmarx » ; suivre la gouvernance du projet.",
          "cvemap est devenu `projectdiscovery/vulnx` ; il interroge l'API hébergée `api.securitycontext.com` (service tiers, variable `VULNX_API_URL` pour en changer).",
          "XingRin annonce un successeur (`yyhuni/lunafox`, créé le 2026-08-29, 73 étoiles).",
          "Le SDK Censys historique annonce la dépréciation prochaine des API Search v1/v2 au profit de la Plateforme Censys (nouveau SDK `censys/censys-sdk-python`, MIT, et CLI `censys/cencli`).",
          "Serpico est archivé en lecture seule depuis le 9 avril 2020 (annonce de l'auteur) ; assetfinder n'a pas reçu de push depuis le 2024-06-07 ; SpiderFoot depuis le 2026-04-13.",
          "Le README de LlamaIndex indique que son focus actuel est l'analyse et l'extraction de documents (offre LlamaCloud)."]: A("- " + s)
A("")
A("### 2.9 Dépendances de données externes\n")
A("NVD : 5 requêtes par 30 s sans clé, 50 avec clé ; EPSS : score quotidien pour chaque CVE ; CISA KEV : CSV et JSON ; ATT&CK : licence MITRE autorisant l'usage commercial avec reproduction du copyright. **Conséquence** : prévoir un miroir local de ces sources plutôt qu'une interrogation en ligne à chaque analyse.\n")

# ---------- 3. catalogue par catégorie ----------
A("## 3. Catalogue par catégorie\n")
A("Légende des verdicts : **Adopter** = brique à retenir sauf obstacle découvert ; **Intégrer** = outil à orchestrer comme processus ou service externe isolé ; **Étudier** = source d'inspiration ou à prototyper ; **Surveiller** = alternative, redondant, ou restriction de licence. ⚠ = licence à conditions particulières (§2). Les fiches complètes à 15 champs sont dans `02-fiches-projets.md`.\n")
ng_by = {}
for g in NG: ng_by.setdefault(g["cat"], []).append(g)
for c in ORDER:
    items = [x for x in RECS if x["cat"] == c]
    A(f"### {c}. {CAT[c]} ({len(items)} projet(s) GitHub" + (f" + {len(ng_by.get(c, []))} hors GitHub" if ng_by.get(c) else "") + ")\n")
    A("| Projet | Langage | Licence | ★ | Dernier commit | Maintenance | Rôle | Verdict |\n|---|---|---|---:|---|---|---|---|")
    for x in items:
        warn = "⚠ " if x["licence_classe"] in ("spec", "agpl") else ""
        mshort = x["maintenance"].split(" (")[0] if x["maintenance"].startswith(("Très", "Actif (", "Actif,")) is False else x["maintenance"]
        mm = x["maintenance"]
        A(f"| [{esc(x['id'])}]({x['url']}) | {esc(x['langage'])} | {warn}{esc(lic_short(x))} | {stars(x['etoiles'])} | {when(x)} | {esc(mm)} | {esc(x['role'])} | {x['verdict']} |")
    if ng_by.get(c):
        A("")
        A("Hors GitHub : " + " ; ".join(f"**{g['nom']}** : {g['verdict']}" for g in ng_by[c]) + " (détails au §4).")
    A("")

# ---------- 4. hors GitHub ----------
A("## 4. Ressources hors GitHub (services, API, données publiques)\n")
A("| Ressource | Catégorie | Type | Faits vérifiés | Analyse et verdict |\n|---|---|---|---|---|")
for g in NG:
    A(f"| [{esc(g['nom'])}]({g['url']}) | {g['cat']} | {esc(g['type'])} | {esc(g['verifie'])} | {esc(g['analyse'])} **{esc(g['verdict'])}** |")
A("")
A("Pages officielles lues le " + VER + " : tenable.com (Nessus), nvd.nist.gov (API NVD), first.org (EPSS), cisa.gov (KEV), portswigger.net (Burp). Les autres lignes sont marquées « non vérifié » lorsque je n'ai pas consulté la source.\n")

# ---------- 5. présélection ----------
A("## 5. Présélection provisoire des 20 projets à intégrer ou étudier (Livrable 2, à confirmer)\n")
A("Provisoire : elle sera confirmée ou modifiée après la matrice comparative (Livrable 3). Critères : adéquation fonctionnelle, maintenance mesurée, licence compatible avec une exploitation commerciale, extensibilité.\n")
SHORTLIST = ["projectdiscovery/nuclei", "projectdiscovery/subfinder", "projectdiscovery/httpx", "projectdiscovery/katana", "projectdiscovery/naabu", "nmap/nmap", "zaproxy/zaproxy", "greenbone/openvas-scanner",
             "temporalio/temporal", "celery/celery", "postgres/postgres", "pgvector/pgvector", "open-policy-agent/opa", "keycloak/keycloak", "openbao/openbao", "gvisor/gvisor",
             "DefectDojo/django-DefectDojo", "j3ssie/osmedeus", "mitre-attack/attack-stix-data", "CVEProject/cvelistV5"]
A("| # | Projet | Verdict | Pourquoi | Réserve de licence |\n|---:|---|---|---|---|")
for i, fn in enumerate(SHORTLIST, 1):
    x = by[fn]; warn = {"perm": "aucune", "weak": "copyleft faible", "gpl": "GPL", "agpl": "AGPL : service isolé", "spec": "voir §2", "content": "contenu"}[x["licence_classe"]]
    if fn == "nmap/nmap": warn = "NPSL : voir §2.2"
    A(f"| {i} | [{x['id']}]({x['url']}) | {x['verdict']} | {esc(x['interet'])} | {warn} |")
A("")

# ---------- 6. écartés ----------
A("## 6. Candidats vérifiés mais non retenus\n")
A(f"{len(others)} dépôts ont été mesurés puis écartés ou mis de côté ; la liste complète avec la raison est dans `candidats-verifies-non-retenus.csv`. Exemples de décisions fondées sur une mesure :\n")
for fn in ["nccgroup/ScoutSuite", "andresriancho/w3af", "jeremylong/DependencyCheck", "TheHive-Project/TheHive", "Azure/PyRIT", "wpscanteam/wpscan", "yyhuni/xingrin", "0x4m4/hexstrike-ai"]:
    if fn in R and fn in REASON and fn in set(o if isinstance(o, str) else o.get('id', o.get('full_name')) for o in others):
        r = R[fn]; A(f"- **{fn}** : {REASON[fn]} (dernier push {r['pushed_at'][:10]}" + (", archivé" if r['archived'] else "") + ")")
A("")
A("## 7. Ce qui n'a pas été fait dans cette étape\n")
for s in ["Aucune architecture, stack définitive, comparaison de plateformes, organisation d'équipes, planning ni estimation de coûts : ces livrables viennent après votre validation de ce catalogue.",
          "Pas de benchmark ni d'essai des outils : l'analyse repose sur les README, les textes de licence et mes connaissances générales (voir §1).",
          "La matrice comparative demandée (Sn1per, ReconFTW, ProjectDiscovery, Faraday, PentestGPT, ZAP, Greenbone, DefectDojo, Metasploit, Nessus) reste à produire ; les faits de base de chacune sont déjà vérifiés dans ce catalogue (sauf Nessus, produit commercial)."]: A("- " + s)
A("")
A("## 8. Questions de cadrage avant de passer à l'architecture\n")
A("Les réponses changent les choix de licence et d'architecture :\n")
for i, s in enumerate(["**Modèle d'exploitation** : service SaaS que vous opérez, logiciel livré chez les clients, ou outil interne ? (Détermine ce qui est « distribué » : Nmap, AGPL, copyleft, §2.)",
                       "**Cible fonctionnelle prioritaire** : gestion de surface d'attaque externe, tests d'intrusion autorisés, gestion des vulnérabilités, ou les trois dès le départ ?",
                       "**Données et IA** : peut-on envoyer des résultats de scan à des API de modèles externes (OpenAI, Claude, Gemini), ou faut-il un hébergement privé ? (Détermine Ollama/vLLM et la passerelle de modèles.)",
                       "**Ressources** : taille d'équipe, budget et échéance visés pour le MVP ?",
                       "**Contraintes réglementaires et d'hébergement** : juridiction, souveraineté des données, certifications visées.",
                       "**Fonctions offensives** : exclues du MVP, ou prévues dès la phase 2 avec validation humaine ?",
                       "**Langage préféré** : Python, Go, ou mixte (les briques de reconnaissance les plus actives sont en Go, l'écosystème IA en Python) ?"], 1): A(f"{i}. {s}")
A("")
open(f"{OUT}/01-catalogue-ressources.md", "w", encoding="utf-8").write("\n".join(L))
print("01-catalogue-ressources.md :", len("\n".join(L)), "caractères")

# ---------- 02 fiches ----------
F = ["# Livrable 1 (annexe) : fiches des 85 projets GitHub\n",
     f"Chaque fiche suit les 15 champs demandés. **Faits vérifiés** (champs 1 à 5, 8 à 10) : API GitHub du {VER}, textes de licence lus. **Analyse** (champs 6, 7, 11 à 14) : README et connaissances générales, non vérifiées ligne à ligne. **Recommandation** (champ 15).\n"]
for c in ORDER:
    F.append(f"\n## {c}. {CAT[c]}\n")
    for x in [y for y in RECS if y["cat"] == c]:
        F.append(f"### {x['nom']}\n")
        F += [f"1. **Nom du projet** : {x['id']}",
              f"2. **URL officielle GitHub** : {x['url']}",
              f"3. **Description** (GitHub, telle quelle) : {x['description'] or '(aucune)'}",
              f"4. **Catégorie** : {x['categorie']}",
              f"5. **Langage** (principal détecté par GitHub) : {x['langage']}",
              f"6. **Architecture technique** *(analyse)* : {x['architecture']}",
              f"7. **Fonctionnalités principales** *(analyse, README)* : {x['fonctionnalites']}",
              f"8. **Niveau de maintenance** *(calculé)* : {x['maintenance']}",
              f"9. **Dernière activité connue** *(vérifiée)* : {x['derniere_activite']}. Étoiles : {stars(x['etoiles'])} ; créé le {x['cree_le']}.",
              f"10. **Licence** *(vérifiée)* : {x['licence']}. Lecture indicative : {x['licence_lecture']}.",
              f"11. **Possibilités d'intégration** *(analyse)* : {x['integration']}",
              f"12. **Dépendances** *(analyse)* : {x['dependances']}",
              f"13. **Avantages** *(analyse)* : {x['avantages']}",
              f"14. **Limites** *(analyse)* : {x['limites']}",
              f"15. **Intérêt stratégique** *(recommandation)* : {x['interet']} **Verdict : {x['verdict']}.**", ""]
open(f"{OUT}/02-fiches-projets.md", "w", encoding="utf-8").write("\n".join(F))
print("02-fiches-projets.md :", len("\n".join(F)), "caractères")

# ---------- données brutes (sans les extraits de README) + méthode ----------
os.makedirs(f"{OUT}/methode", exist_ok=True)
raw = json.loads(json.dumps(DATA))
for r in raw["repos"].values(): r.pop("readme_head", None); r.pop("readme_file", None)
json.dump(raw, open(f"{OUT}/methode/donnees-github-verifiees.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for f in ["collect2.py", "collect_extra.py", "build_catalog.py", "render_md.py", "notes_a.py", "notes_c.py", "notes_g.py", "notes_fix.py"]: shutil.copy(f, f"{OUT}/methode/{f}")
print("méthode copiée")
