# Livrable 1 : catalogue des ressources technologiques

**Plateforme de cybersécurité automatisée, étape de cartographie (avant toute conception d'architecture).**  
Données vérifiées le **2026-11-29**. Ce document ne contient aucun code ; il prépare les livrables suivants (matrice comparative, architecture, stack).

## En bref

- **99 ressources** cataloguées : **85 projets GitHub** mesurés à la source et **14 ressources hors GitHub** (services, API, données publiques), choisies parmi **162 dépôts candidats vérifiés** (les non retenus restent dans `candidats-verifies-non-retenus.csv` avec leur raison).
- **Maintenance** : sur les 85 projets, 67 sont très actifs et 12 actifs (79 au total), 2 actifs d'après leurs PR fusionnées, 1 à faible activité, 2 inactifs et 1 archivé.
- **Licences** (lues dans les fichiers, pas seulement dans les métadonnées) : 52 permissives, 4 à copyleft faible, 11 GPL, 4 AGPL, 13 à conditions particulières, 1 licence de contenu. **Les licences sont le principal risque du projet** (§2).
- **Trois constats qui changent la conception** : (1) la licence de Sn1per interdit de créer un produit ou service à partir de son code ; (2) les licences de Nmap et de sqlmap qualifient d'« œuvre dérivée » une application conçue pour exécuter l'outil et analyser ses résultats ; (3) plusieurs briques courantes ne sont plus sous licence ouverte standard (Redis ≥ 8, n8n, MongoDB, Elasticsearch, Terraform, Vault).
- **Rien n'est recommandé pour sa seule popularité** : les agents IA offensifs autonomes les plus étoilés sont des dépôts récents que je ne recommande pas (§2.7).

## 1. Méthode et niveau de preuve

Trois niveaux sont distingués partout, comme demandé :

| Niveau | Contenu | Source |
|---|---|---|
| **Fait vérifié** | URL, description, langage, étoiles, dates, licence, activité (commits sur 90 jours, dernier commit, PR fusionnées), archivage | API de recherche GitHub interrogée le 2026-11-29 ; texte des fichiers de licence et des README lus en brut ; pages officielles pour les ressources hors GitHub |
| **Analyse** | Architecture, fonctionnalités, dépendances, intégration, avantages, limites | README lus + connaissances générales ; **non vérifiée ligne à ligne** ; à confirmer par un prototype avant décision |
| **Recommandation** | Verdict (adopter, intégrer, étudier, surveiller), intérêt stratégique | Jugement de l'équipe, **à discuter** ; la présélection du §5 est provisoire |

**Règles de calcul de la maintenance** (appliquées automatiquement) : *très actif* = au moins 30 commits en 90 jours et dernier commit sous 30 jours ; *actif* = au moins un commit en 90 jours (cadence faible sous 10) ; *faible* = aucun commit en 90 jours mais un dans l'année ; *inactif* = aucun commit retrouvé en 365 jours ; *archivé* = dépôt en lecture seule. Les commits sont ceux de la **branche par défaut** ; le « dernier push » (toutes branches) est donné à part car il surestime parfois l'activité (exemple vérifié : Amass, push le 2026-11-29, dernier commit de branche par défaut le 2026-10-25).

**Langage** : c'est le langage dominant détecté par GitHub, pas toujours la pile réelle (exemple : reNgine apparaît en « HTML » ; nuclei-templates en « JavaScript » alors qu'il s'agit surtout de modèles YAML).

**Limites de la vérification** : (a) la recherche de commits GitHub ne retrouve pas tous les dépôts : pour reNgine et Nikto, j'ai recoupé avec les pull requests fusionnées ; (b) `github.com` n'était pas joignable depuis mon environnement (je n'ai donc pas consulté les pages de releases, issues ni wikis) ; (c) les prix et quotas des services commerciaux n'ont pas été vérifiés, sauf indication contraire ; (d) la lecture des licences est **indicative et ne constitue pas un avis juridique**.

## 2. Constats transverses

*Les citations de licences sont des traductions libres des textes anglais, sauf celles laissées en anglais ; elles ne remplacent pas la lecture des textes originaux.*

### 2.1 Licence de Sn1per : s'inspirer des fonctions, jamais du code

Le fichier `LICENSE.md` du dépôt (lu localement) impose notamment : (2) *« You may not rename or rebrand the Project »* ; (3) *« You agree not to create any product or service from any part of the Code from this Project, paid or free »* ; (4) ne pas re-licencier le code. **Conséquence** : pas de réutilisation de code, de scripts ni de marque ; une approche « salle blanche » à partir des fonctions publiques est indispensable. Sn1per reste utile comme référence fonctionnelle (30 modes, intégrations annoncées).

### 2.2 Nmap : ne pas l'embarquer dans le produit sans licence OEM

La NPSL 0.95 (texte lu) est décrite comme *basée sur la GPLv2 mais incompatible avec elle*. Elle considère comme œuvre dérivée un logiciel qui *« intègre du code »*, *« lit ou inclut les fichiers de données (nmap-os-db, nmap-service-probes) »*, *« est conçu spécifiquement pour exécuter Nmap et analyser ses résultats »* ou *« inclut Nmap dans un installateur exécutable propriétaire »*. Elle précise toutefois que les logiciels qui analysent des résultats fournis par un utilisateur ou exécutent un Nmap **déjà installé par l'utilisateur** ne sont pas liés par cette définition dans la mesure où le droit d'auteur le permet. Elle renvoie les entreprises qui incorporent Nmap dans leurs produits vers l'offre **Nmap OEM**. **Conséquence** : n'exécuter que le Nmap installé par l'opérateur et ne jamais le livrer dans nos images, ou acheter la licence OEM ; avis juridique requis.

### 2.3 sqlmap : l'orchestration automatique tombe dans sa définition d'œuvre dérivée

Sa licence (GPL-2.0 ou ultérieure *avec clarifications*) énumère comme œuvre dérivée toute application qui *« exécute sqlmap et analyse les résultats »* (par opposition aux simples menus d'exécution qui affichent la sortie brute) et indique vendre des licences alternatives. **Conséquence** : exclure sqlmap du pipeline automatique, ou négocier une licence commerciale. C'est aussi une fonction d'exploitation, donc soumise à validation humaine de toute façon.

### 2.4 Nikto, WPScan : restrictions sur les données et l'usage commercial

Nikto : code sous GPL-3.0, mais les fichiers de base de données *ne sont pas sous GPL* et ne peuvent être distribués qu'avec le paquet officiel, pour Nikto seulement ; l'auteur publie une politique d'usage commercial. WPScan (non retenu) : sa licence exige une licence commerciale pour *« les cas qui incluent la commercialisation »*.

### 2.5 Copyleft réseau : quatre projets retenus sont sous AGPL-3.0

Masscan, BBOT, gvmd (Greenbone) et Grafana sont sous AGPL-3.0 (Redis ≥ 8 l'offre aussi parmi ses options). **Conséquence** : les exécuter comme processus ou services séparés, sans les modifier ni les intégrer à notre code ; pas d'embarquement dans un produit livré.

### 2.6 Briques « open source » qui ne le sont plus au sens standard

| Brique | Licence lue | Alternative vérifiée |
|---|---|---|
| Redis ≥ 8 | RSALv2, SSPLv1 ou AGPLv3 au choix ; ≤ 7.2 en BSD-3-Clause | Valkey, fork BSD-3-Clause (README : forké juste avant le changement de licence) |
| Terraform | BUSL 1.1, concédant IBM | OpenTofu, MPL-2.0 |
| Vault | BUSL 1.1, concédant IBM | OpenBao, MPL-2.0 |
| MongoDB (serveur) | SSPL v1 | PostgreSQL (licence PostgreSQL) avec JSONB |
| Elasticsearch | AGPL-3.0 seule, SSPL v1 ou Elastic License 2.0 | OpenSearch, Apache-2.0 |
| n8n | Sustainable Use License : usage interne ou non commercial, distribution gratuite non commerciale seulement | aucune alternative retenue : exclure du produit |
| LiteLLM, SysReptor | cœur MIT + répertoire « enterprise » ; licence communautaire personnalisée | à valider juridiquement |

### 2.7 La popularité n'est pas un critère de confiance

La découverte par sujets GitHub fait remonter des **agents IA de pentest autonomes à très forte popularité**. Relevé du 2026-11-29 : `BaaRai/ARTEX`, créé le 2026-10-08 (soit environ sept semaines) et déjà à 25 308 étoiles, AGPL-3.0 ; `oritera/Cairn`, créé le 2026-04-19, 6 197 étoiles, AGPL-3.0 ; `0x4m4/hexstrike-ai`, créé le 2025-07-10, 13 991 étoiles, MIT, dernier commit il y a 118 jours ; `GH05TCREW/pentestagent`, créé le 2025-05-15, 3 351 étoiles. Le dépôt `ThreatDefence/agentic-attack-detections` (créé le 2026-11-20) décrit des règles de détection et des IOC pour des frameworks d'attaque par agents IA, dont ARTEX, Cairn et HexStrike (description GitHub). Une telle croissance en quelques semaines n'est pas une preuve de qualité. Je **n'ai pas audité ces projets** et je ne les recommande pas : un outil offensif populaire et récent est aussi un risque de chaîne d'approvisionnement. PentestGPT (créé le 2023-02-27), seul agent retenu à titre d'étude, n'a pas eu de commit depuis 138 jours.

### 2.8 Projets en transition ou déplacés (vérifié)

- Caldera est désormais hébergé sous `apache/caldera` (liens du README), toujours décrit comme projet de recherche actif du MITRE.
- ZAP : le README affiche « The Zed Attack Proxy (ZAP) by Checkmarx » ; suivre la gouvernance du projet.
- cvemap est devenu `projectdiscovery/vulnx` ; il interroge l'API hébergée `api.securitycontext.com` (service tiers, variable `VULNX_API_URL` pour en changer).
- XingRin annonce un successeur (`yyhuni/lunafox`, créé le 2026-08-29, 73 étoiles).
- Le SDK Censys historique annonce la dépréciation prochaine des API Search v1/v2 au profit de la Plateforme Censys (nouveau SDK `censys/censys-sdk-python`, MIT, et CLI `censys/cencli`).
- Serpico est archivé en lecture seule depuis le 9 avril 2020 (annonce de l'auteur) ; assetfinder n'a pas reçu de push depuis le 2024-06-07 ; SpiderFoot depuis le 2026-04-13.
- Le README de LlamaIndex indique que son focus actuel est l'analyse et l'extraction de documents (offre LlamaCloud).

### 2.9 Dépendances de données externes

NVD : 5 requêtes par 30 s sans clé, 50 avec clé ; EPSS : score quotidien pour chaque CVE ; CISA KEV : CSV et JSON ; ATT&CK : licence MITRE autorisant l'usage commercial avec reproduction du copyright. **Conséquence** : prévoir un miroir local de ces sources plutôt qu'une interrogation en ligne à chaque analyse.

## 3. Catalogue par catégorie

Légende des verdicts : **Adopter** = brique à retenir sauf obstacle découvert ; **Intégrer** = outil à orchestrer comme processus ou service externe isolé ; **Étudier** = source d'inspiration ou à prototyper ; **Surveiller** = alternative, redondant, ou restriction de licence. ⚠ = licence à conditions particulières (§2). Les fiches complètes à 15 champs sont dans `02-fiches-projets.md`.

### A. Reconnaissance et OSINT (11 projet(s) GitHub + 2 hors GitHub)

| Projet | Langage | Licence | ★ | Dernier commit | Maintenance | Rôle | Verdict |
|---|---|---|---:|---|---|---|---|
| [owasp-amass/amass](https://github.com/owasp-amass/amass) | Go | Apache-2.0 | 15 574 | 2026-10-25 | Actif, cadence faible (4 commit(s) en 90 j) | Cartographie de la surface d'attaque (sous-domaines, ASN, relations d'actifs) | Intégrer (outil externe isolé) |
| [projectdiscovery/subfinder](https://github.com/projectdiscovery/subfinder) | Go | MIT | 14 896 | 2026-11-26 | Très actif (98 commits en 90 j) | Énumération passive de sous-domaines | Adopter |
| [tomnomnom/assetfinder](https://github.com/tomnomnom/assetfinder) | Go | MIT | 3 720 | 2024-06-07 (push) | Inactif : aucun commit retrouvé sur 365 j, dernier push il y a 905 j | Énumération de domaines et sous-domaines liés | Surveiller ou écarter |
| [projectdiscovery/httpx](https://github.com/projectdiscovery/httpx) | Go | MIT | 10 672 | 2026-11-26 | Très actif (161 commits en 90 j) | Sonde HTTP : services web vivants, technologies, titres, codes | Adopter |
| [projectdiscovery/katana](https://github.com/projectdiscovery/katana) | Go | MIT | 17 911 | 2026-11-26 | Très actif (291 commits en 90 j) | Exploration (crawl) d'applications web, JavaScript compris | Adopter |
| [projectdiscovery/uncover](https://github.com/projectdiscovery/uncover) | Go | MIT | 3 130 | 2026-11-16 | Actif (19 commits en 90 j) | Interrogation unifiée de moteurs de recherche d'hôtes exposés | Intégrer (outil externe isolé) |
| [laramies/theHarvester](https://github.com/laramies/theHarvester) | Python | GPL-2.0 | 18 478 | 2026-11-21 | Très actif (148 commits en 90 j) | Collecte OSINT sur un domaine (hôtes, e-mails, IP, ASN) | Intégrer (outil externe isolé) |
| [blacklanternsecurity/bbot](https://github.com/blacklanternsecurity/bbot) | Python | ⚠ AGPL-3.0 | 11 270 | 2026-11-18 | Très actif (265 commits en 90 j) | Scanner récursif multi-usage (reconnaissance, ASM) piloté par modules | Étudier (inspiration) |
| [smicallef/spiderfoot](https://github.com/smicallef/spiderfoot) | Python | MIT | 25 089 | 2026-04-13 (push) | Inactif : aucun commit retrouvé sur 365 j, dernier push il y a 230 j | Automatisation OSINT avec corrélation | Étudier (inspiration) |
| [testssl/testssl.sh](https://github.com/testssl/testssl.sh) | Shell | GPL-2.0 | 9 287 | 2026-11-28 | Très actif (167 commits en 90 j) | Analyse de la configuration TLS/SSL et des certificats | Intégrer (outil externe isolé) |
| [censys/censys-sdk-python](https://github.com/censys/censys-sdk-python) | Python | MIT | 11 | 2026-11-20 | Actif (15 commits en 90 j) | SDK Python pour la Plateforme Censys (successeur du SDK historique) | Intégrer (bibliothèque) |

Hors GitHub : **Shodan** : Intégrer (service externe) ; **Censys (Plateforme et API)** : Intégrer (service externe) (détails au §4).

### L. Plateformes intégrées (concurrents et inspirations) (6 projet(s) GitHub + 1 hors GitHub)

| Projet | Langage | Licence | ★ | Dernier commit | Maintenance | Rôle | Verdict |
|---|---|---|---:|---|---|---|---|
| [1N3/Sn1per](https://github.com/1N3/Sn1per) | Shell | ⚠ EULA Sn1per (interdit tout produit) | 11 592 | 2026-11-23 | Actif, cadence faible (2 commit(s) en 90 j) | Plateforme de référence : orchestration de reconnaissance et de scans (inspiration fonctionnelle) | Étudier (inspiration) |
| [six2dez/reconftw](https://github.com/six2dez/reconftw) | Shell | MIT | 8 420 | 2026-10-29 | Actif (14 commits en 90 j) | Chaîne de reconnaissance automatisée (inspiration de pipeline) | Étudier (inspiration) |
| [j3ssie/osmedeus](https://github.com/j3ssie/osmedeus) | Go | MIT | 6 676 | 2026-11-25 | Actif (28 commits en 90 j) | Moteur d'orchestration déclaratif pour la sécurité (concurrent et inspiration directe) | Étudier (inspiration) |
| [yogeshojha/rengine](https://github.com/yogeshojha/rengine) | HTML | GPL-3.0 | 8 965 | 2026-11-20 (push) | Actif d'après les PR fusionnées (1 en 90 j) ; commits non retrouvés par la recherche | Plateforme web de reconnaissance et de scan de vulnérabilités | Étudier (inspiration) |
| [pablosnt/rekono](https://github.com/pablosnt/rekono) | Python | GPL-3.0 | 631 | 2026-09-27 | Actif, cadence faible (8 commit(s) en 90 j) | Automatisation de la reconnaissance et de l'évaluation (pipeline outils) | Étudier (inspiration) |
| [OWASP/Nettacker](https://github.com/OWASP/Nettacker) | Python | Apache-2.0 | 5 769 | 2026-11-28 | Très actif (35 commits en 90 j) | Framework automatisé de collecte d'informations et d'évaluation (projet OWASP) | Étudier (inspiration) |

Hors GitHub : **ProjectDiscovery (écosystème)** : Adopter (détails au §4).

### B. Découverte réseau et scan (4 projet(s) GitHub)

| Projet | Langage | Licence | ★ | Dernier commit | Maintenance | Rôle | Verdict |
|---|---|---|---:|---|---|---|---|
| [nmap/nmap](https://github.com/nmap/nmap) | C | ⚠ NPSL 0.95 | 14 124 | 2026-11-29 | Très actif (140 commits en 90 j) | Découverte d'hôtes, ports, services et versions ; scripts NSE | Intégrer (outil externe, Nmap de l'opérateur, voir licence) |
| [robertdavidgraham/masscan](https://github.com/robertdavidgraham/masscan) | C | ⚠ AGPL-3.0 | 26 196 | 2026-10-05 | Actif, cadence faible (2 commit(s) en 90 j) | Scan de ports à très grande échelle | Intégrer (outil externe isolé, AGPL, débit plafonné) |
| [projectdiscovery/naabu](https://github.com/projectdiscovery/naabu) | Go | MIT | 6 418 | 2026-11-28 | Très actif (98 commits en 90 j) | Découverte rapide de ports | Adopter |
| [bee-san/RustScan](https://github.com/bee-san/RustScan) | Rust | GPL-3.0 | 20 856 | 2026-11-04 | Très actif (57 commits en 90 j) | Découverte rapide de ports puis passage à nmap | Surveiller ou écarter |

### C. Évaluation des vulnérabilités et données de vulnérabilités (9 projet(s) GitHub + 4 hors GitHub)

| Projet | Langage | Licence | ★ | Dernier commit | Maintenance | Rôle | Verdict |
|---|---|---|---:|---|---|---|---|
| [projectdiscovery/nuclei](https://github.com/projectdiscovery/nuclei) | Go | MIT | 33 431 | 2026-11-26 | Très actif (893 commits en 90 j) | Moteur de détection de vulnérabilités par modèles YAML | Adopter |
| [projectdiscovery/nuclei-templates](https://github.com/projectdiscovery/nuclei-templates) | JavaScript | MIT | 13 435 | 2026-11-29 | Très actif (3 863 commits en 90 j) | Bibliothèque communautaire de templates de détection | Adopter (contenu tiers à auditer) |
| [projectdiscovery/vulnx](https://github.com/projectdiscovery/vulnx) | Go | MIT | 2 763 | 2026-11-25 | Très actif (61 commits en 90 j) | Exploration de données CVE en ligne de commande (anciennement cvemap) | Étudier (inspiration) |
| [greenbone/openvas-scanner](https://github.com/greenbone/openvas-scanner) | Rust | GPL-2.0 | 4 968 | 2026-11-26 | Très actif (302 commits en 90 j) | Moteur d'exécution de tests de vulnérabilité (Greenbone Community Edition) | Intégrer (outil externe isolé) |
| [greenbone/gvmd](https://github.com/greenbone/gvmd) | C | ⚠ AGPL-3.0 | 381 | 2026-11-26 | Très actif (251 commits en 90 j) | Service central de gestion des scans Greenbone | Intégrer (service isolé, AGPL) |
| [sullo/nikto](https://github.com/sullo/nikto) | Perl | ⚠ GPL-3.0 + restrictions (données) | 10 892 | 2026-08-15 | Actif d'après les PR fusionnées (1 en 90 j) ; commits non retrouvés par la recherche | Scanner de serveurs web | Surveiller ou écarter |
| [aquasecurity/trivy](https://github.com/aquasecurity/trivy) | Go | Apache-2.0 | 39 876 | 2026-11-27 | Très actif (183 commits en 90 j) | Scan de vulnérabilités de conteneurs, dépendances, IaC et secrets | Intégrer (outil externe isolé) |
| [CVEProject/cvelistV5](https://github.com/CVEProject/cvelistV5) | - | ⚠ Aucune déclarée | 3 338 | 2026-11-29 | Très actif (437 commits en 90 j) | Enregistrements CVE officiels au format JSON 5 | Adopter (données) |
| [cisagov/vulnrichment](https://github.com/cisagov/vulnrichment) | - | CC0-1.0 | 893 | 2026-11-29 | Très actif (1 241 commits en 90 j) | Enrichissement CISA des enregistrements CVE (ADP) | Intégrer (données) |

Hors GitHub : **Nessus (Tenable)** : Surveiller (comparaison, connecteur éventuel) ; **NVD, API du NIST** : Adopter ; **CISA KEV (Known Exploited Vulnerabilities)** : Adopter ; **FIRST EPSS** : Adopter (détails au §4).

### D. Sécurité des applications web (6 projet(s) GitHub + 1 hors GitHub)

| Projet | Langage | Licence | ★ | Dernier commit | Maintenance | Rôle | Verdict |
|---|---|---|---:|---|---|---|---|
| [zaproxy/zaproxy](https://github.com/zaproxy/zaproxy) | Java | Apache-2.0 | 16 320 | 2026-11-27 | Très actif (117 commits en 90 j) | Scanner et proxy d'interception web (DAST) | Adopter |
| [wapiti-scanner/wapiti](https://github.com/wapiti-scanner/wapiti) | Python | GPL-2.0 | 1 920 | 2026-11-27 | Très actif (56 commits en 90 j) | Scanner de vulnérabilités web en boîte noire | Surveiller ou écarter |
| [sqlmapproject/sqlmap](https://github.com/sqlmapproject/sqlmap) | Python | ⚠ GPL-2.0+ + clarifications | 39 078 | 2026-11-24 | Très actif (162 commits en 90 j) | Détection et exploitation d'injections SQL | Surveiller ou écarter |
| [ffuf/ffuf](https://github.com/ffuf/ffuf) | Go | MIT | 17 133 | 2026-09-26 | Actif, cadence faible (9 commit(s) en 90 j) | Fuzzing web (chemins, paramètres, hôtes virtuels) | Intégrer (outil externe isolé) |
| [OWASP/wstg](https://github.com/OWASP/wstg) | CSS | CC-BY-SA-4.0 | 10 498 | 2026-11-27 | Très actif (248 commits en 90 j) | Guide de référence des tests de sécurité web | Étudier (référentiel) |
| [juice-shop/juice-shop](https://github.com/juice-shop/juice-shop) | TypeScript | MIT | 14 577 | 2026-11-28 | Très actif (605 commits en 90 j) | Application volontairement vulnérable pour tests et formation | Intégrer (cible de test du laboratoire) |

Hors GitHub : **Burp Suite (PortSwigger)** : Surveiller (poste du testeur, pas une brique) (détails au §4).

### E. Orchestration, files et automatisation (7 projet(s) GitHub)

| Projet | Langage | Licence | ★ | Dernier commit | Maintenance | Rôle | Verdict |
|---|---|---|---:|---|---|---|---|
| [celery/celery](https://github.com/celery/celery) | Python | BSD-3-Clause | 29 286 | 2026-11-29 | Très actif (373 commits en 90 j) | File de tâches distribuée Python | Intégrer (bibliothèque et workers, option MVP) |
| [temporalio/temporal](https://github.com/temporalio/temporal) | Go | MIT | 24 740 | 2026-11-27 | Très actif (542 commits en 90 j) | Plateforme d'exécution durable de workflows | Adopter |
| [PrefectHQ/prefect](https://github.com/PrefectHQ/prefect) | Python | Apache-2.0 | 24 258 | 2026-11-27 | Très actif (647 commits en 90 j) | Orchestration de workflows de données en Python | Surveiller ou écarter |
| [apache/airflow](https://github.com/apache/airflow) | Python | Apache-2.0 | 47 741 | 2026-11-28 | Très actif (2 727 commits en 90 j) | Planificateur et orchestrateur de workflows en DAG | Surveiller ou écarter |
| [rabbitmq/rabbitmq-server](https://github.com/rabbitmq/rabbitmq-server) | JavaScript | MPL-2.0 (+ Apache-2.0) | 13 987 | 2026-11-27 | Très actif (1 284 commits en 90 j) | Broker de messages multi-protocole | Intégrer (service, si Celery) |
| [redis/redis](https://github.com/redis/redis) | C | ⚠ RSALv2 / SSPLv1 / AGPLv3 (≥ 8) | 77 768 | 2026-11-27 | Très actif (208 commits en 90 j) | Magasin clé-valeur en mémoire (cache, files, verrous) | Intégrer (service, après revue de licence) |
| [n8n-io/n8n](https://github.com/n8n-io/n8n) | TypeScript | ⚠ Sustainable Use License | 212 449 | 2026-11-29 | Très actif (4 716 commits en 90 j) | Automatisation de workflows low-code avec agents IA | Surveiller ou écarter |

### F. Frameworks offensifs et référentiels d'attaque (usage autorisé uniquement) (5 projet(s) GitHub + 1 hors GitHub)

| Projet | Langage | Licence | ★ | Dernier commit | Maintenance | Rôle | Verdict |
|---|---|---|---:|---|---|---|---|
| [rapid7/metasploit-framework](https://github.com/rapid7/metasploit-framework) | Ruby | BSD-3-Clause | 39 707 | 2026-11-27 | Très actif (926 commits en 90 j) | Framework d'exploitation et de post-exploitation | Surveiller ou écarter |
| [BishopFox/sliver](https://github.com/BishopFox/sliver) | Go | GPL-3.0 | 12 457 | 2026-11-25 | Très actif (148 commits en 90 j) | Framework d'émulation d'adversaire et de red team (C2) | Surveiller ou écarter |
| [apache/caldera](https://github.com/apache/caldera) | Python | Apache-2.0 | 7 579 | 2026-11-19 | Actif, cadence faible (5 commit(s) en 90 j) | Plateforme d'émulation d'adversaire automatisée (MITRE Caldera) | Étudier (inspiration) |
| [redcanaryco/atomic-red-team](https://github.com/redcanaryco/atomic-red-team) | C | MIT | 12 940 | 2026-11-06 | Très actif (61 commits en 90 j) | Bibliothèque de tests de détection mappés à ATT&CK | Étudier (inspiration) |
| [mitre-attack/attack-stix-data](https://github.com/mitre-attack/attack-stix-data) | - | Licence MITRE (usage commercial permis) | 737 | 2026-11-05 | Actif, cadence faible (6 commit(s) en 90 j) | Base de connaissances ATT&CK au format STIX | Adopter (données) |

Hors GitHub : **MITRE ATT&CK (base de connaissances)** : Adopter (détails au §4).

### G. Intelligence artificielle et security intelligence (12 projet(s) GitHub + 3 hors GitHub)

| Projet | Langage | Licence | ★ | Dernier commit | Maintenance | Rôle | Verdict |
|---|---|---|---:|---|---|---|---|
| [langchain-ai/langchain](https://github.com/langchain-ai/langchain) | Python | MIT | 150 139 | 2026-11-28 | Très actif (607 commits en 90 j) | Bibliothèque d'abstractions pour applications LLM | Surveiller ou écarter |
| [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | Python | MIT | 45 568 | 2026-11-25 | Très actif (280 commits en 90 j) | Orchestration d'agents à état (graphes) | Intégrer (outil externe isolé) |
| [run-llama/llama_index](https://github.com/run-llama/llama_index) | Python | MIT | 53 064 | 2026-11-26 | Très actif (67 commits en 90 j) | Framework de récupération de données et RAG | Surveiller ou écarter |
| [ollama/ollama](https://github.com/ollama/ollama) | Go | MIT | 188 493 | 2026-11-28 | Très actif (324 commits en 90 j) | Exécution locale de modèles ouverts | Intégrer (service local optionnel) |
| [vllm-project/vllm](https://github.com/vllm-project/vllm) | Python | Apache-2.0 | 97 816 | 2026-11-29 | Très actif (5 835 commits en 90 j) | Serveur d'inférence LLM haute performance | Surveiller ou écarter |
| [anthropics/anthropic-sdk-python](https://github.com/anthropics/anthropic-sdk-python) | Python | Apache-2.0 | 4 121 | 2026-11-24 | Très actif (599 commits en 90 j) | SDK officiel Python de l'API Claude | Intégrer (bibliothèque) |
| [openai/openai-python](https://github.com/openai/openai-python) | Python | Apache-2.0 | 32 281 | 2026-11-26 | Très actif (413 commits en 90 j) | SDK officiel Python de l'API OpenAI | Intégrer (bibliothèque) |
| [googleapis/python-genai](https://github.com/googleapis/python-genai) | Python | Apache-2.0 | 4 096 | 2026-11-24 | Très actif (255 commits en 90 j) | SDK officiel Python de l'API Gemini | Intégrer (bibliothèque) |
| [BerriAI/litellm](https://github.com/BerriAI/litellm) | Python | MIT (+ dossier enterprise) | 64 114 | 2026-11-29 | Très actif (11 859 commits en 90 j) | Passerelle unifiée vers plus de 100 modèles (AI Gateway) | Étudier (inspiration) |
| [qdrant/qdrant](https://github.com/qdrant/qdrant) | Rust | Apache-2.0 | 35 760 | 2026-11-16 | Très actif (746 commits en 90 j) | Base de données vectorielle | Étudier (inspiration) |
| [pgvector/pgvector](https://github.com/pgvector/pgvector) | C | PostgreSQL License | 23 860 | 2026-11-28 | Très actif (140 commits en 90 j) | Recherche vectorielle dans PostgreSQL | Adopter |
| [GreyDGL/PentestGPT](https://github.com/GreyDGL/PentestGPT) | Python | MIT | 16 670 | 2026-07-14 | Faible : aucun commit en 90 j, dernier il y a 138 j | Agent LLM d'aide au test d'intrusion (recherche) | Étudier (inspiration) |

Hors GitHub : **API OpenAI** : Intégrer (service externe, derrière une passerelle) ; **API Claude (Anthropic)** : Intégrer (service externe, derrière une passerelle) ; **API Gemini (Google)** : Intégrer (service externe, derrière une passerelle) (détails au §4).

### H. Bases de données et data intelligence (4 projet(s) GitHub)

| Projet | Langage | Licence | ★ | Dernier commit | Maintenance | Rôle | Verdict |
|---|---|---|---:|---|---|---|---|
| [postgres/postgres](https://github.com/postgres/postgres) | C | PostgreSQL License | 22 994 | 2026-11-29 | Très actif (938 commits en 90 j) | Base relationnelle principale | Adopter |
| [mongodb/mongo](https://github.com/mongodb/mongo) | C++ | ⚠ SSPL v1 | 28 751 | 2026-11-27 | Très actif (2 182 commits en 90 j) | Base documentaire | Surveiller ou écarter |
| [elastic/elasticsearch](https://github.com/elastic/elasticsearch) | Java | ⚠ AGPL / SSPL / ELv2 | 78 822 | 2026-11-29 | Très actif (4 325 commits en 90 j) | Moteur de recherche et d'analytique | Surveiller ou écarter |
| [opensearch-project/OpenSearch](https://github.com/opensearch-project/OpenSearch) | Java | Apache-2.0 | 14 087 | 2026-11-27 | Très actif (323 commits en 90 j) | Moteur de recherche et d'analytique ouvert | Intégrer (service, phase 3) |

### I. Infrastructure et DevSecOps (9 projet(s) GitHub + 2 hors GitHub)

| Projet | Langage | Licence | ★ | Dernier commit | Maintenance | Rôle | Verdict |
|---|---|---|---:|---|---|---|---|
| [moby/moby](https://github.com/moby/moby) | Go | Apache-2.0 | 72 330 | 2026-11-27 | Très actif (1 212 commits en 90 j) | Moteur de conteneurs (Docker Engine) | Adopter |
| [kubernetes/kubernetes](https://github.com/kubernetes/kubernetes) | Go | Apache-2.0 | 129 355 | 2026-11-27 | Très actif (3 295 commits en 90 j) | Orchestrateur de conteneurs | Intégrer (exploitation, phase 2 ou 3) |
| [hashicorp/terraform](https://github.com/hashicorp/terraform) | Go | ⚠ BUSL 1.1 | 50 396 | 2026-11-27 | Très actif (354 commits en 90 j) | Infrastructure as code | Surveiller ou écarter |
| [opentofu/opentofu](https://github.com/opentofu/opentofu) | Go | MPL-2.0 | 31 035 | 2026-11-27 | Très actif (174 commits en 90 j) | Fork ouvert de Terraform | Adopter |
| [ansible/ansible](https://github.com/ansible/ansible) | Python | GPL-3.0 | 71 576 | 2026-11-23 | Très actif (102 commits en 90 j) | Automatisation de configuration | Intégrer (outil d'exploitation) |
| [prometheus/prometheus](https://github.com/prometheus/prometheus) | Go | Apache-2.0 | 68 026 | 2026-11-27 | Très actif (828 commits en 90 j) | Collecte de métriques et alertes | Adopter |
| [grafana/grafana](https://github.com/grafana/grafana) | Go | ⚠ AGPL-3.0 | 78 318 | 2026-11-29 | Très actif (4 049 commits en 90 j) | Tableaux de bord et alertes | Intégrer (usage interne seulement, AGPL) |
| [open-telemetry/opentelemetry-collector](https://github.com/open-telemetry/opentelemetry-collector) | Go | Apache-2.0 | 7 819 | 2026-11-26 | Très actif (385 commits en 90 j) | Collecteur de télémétrie (traces, métriques, journaux) | Adopter |
| [hashicorp/vault](https://github.com/hashicorp/vault) | Go | ⚠ BUSL 1.1 | 36 576 | 2026-11-25 | Très actif (846 commits en 90 j) | Gestion de secrets | Surveiller ou écarter |

Hors GitHub : **GitLab CI/CD** : Surveiller (choix lié à l'hébergement du code) ; **GitHub Actions** : Surveiller (choix lié à l'hébergement du code) (détails au §4).

### K. Contrôles de sécurité de la plateforme (autorisation, isolation, secrets, identité) (6 projet(s) GitHub)

| Projet | Langage | Licence | ★ | Dernier commit | Maintenance | Rôle | Verdict |
|---|---|---|---:|---|---|---|---|
| [openbao/openbao](https://github.com/openbao/openbao) | Go | MPL-2.0 | 9 315 | 2026-11-26 | Très actif (356 commits en 90 j) | Gestion de secrets (fork ouvert de Vault) | Adopter |
| [open-policy-agent/opa](https://github.com/open-policy-agent/opa) | Go | Apache-2.0 | 12 542 | 2026-11-27 | Très actif (448 commits en 90 j) | Moteur de politiques d'autorisation (Rego) | Adopter |
| [keycloak/keycloak](https://github.com/keycloak/keycloak) | Java | Apache-2.0 | 38 120 | 2026-11-27 | Très actif (967 commits en 90 j) | Gestion des identités et des accès | Adopter |
| [gvisor/gvisor](https://github.com/gvisor/gvisor) | Go | Apache-2.0 | 20 151 | 2026-11-29 | Très actif (2 151 commits en 90 j) | Noyau applicatif d'isolation des conteneurs | Adopter |
| [firecracker-microvm/firecracker](https://github.com/firecracker-microvm/firecracker) | Rust | Apache-2.0 | 38 271 | 2026-11-27 | Très actif (642 commits en 90 j) | Micro-machines virtuelles légères | Étudier (inspiration) |
| [getsops/sops](https://github.com/getsops/sops) | Go | MPL-2.0 | 23 900 | 2026-11-23 | Actif (26 commits en 90 j) | Chiffrement de fichiers de secrets | Intégrer (outil d'exploitation) |

### J. Reporting et gestion des vulnérabilités (6 projet(s) GitHub)

| Projet | Langage | Licence | ★ | Dernier commit | Maintenance | Rôle | Verdict |
|---|---|---|---:|---|---|---|---|
| [DefectDojo/django-DefectDojo](https://github.com/DefectDojo/django-DefectDojo) | Python | BSD-3-Clause | 5 295 | 2026-11-23 | Très actif (1 098 commits en 90 j) | Gestion unifiée des vulnérabilités (ASPM) | Intégrer (outil externe isolé) |
| [infobyte/faraday](https://github.com/infobyte/faraday) | Python | GPL-3.0 | 6 991 | 2026-11-27 | Très actif (226 commits en 90 j) | Plateforme collaborative de gestion de vulnérabilités | Étudier (inspiration) |
| [dradis/dradis-ce](https://github.com/dradis/dradis-ce) | Ruby | GPL-2.0 | 849 | 2026-11-27 | Très actif (438 commits en 90 j) | Reporting et collaboration de pentest (Community Edition) | Étudier (inspiration) |
| [BuffaloWill/Serpico](https://github.com/BuffaloWill/Serpico) | JavaScript | ⚠ Aucune lue (archivé) | 1 113 | 2020-05-03 (push) | Archivé (lecture seule) | Génération de rapports de pentest (archivé) | Surveiller ou écarter |
| [Syslifters/sysreptor](https://github.com/Syslifters/sysreptor) | Python | ⚠ SysReptor Community License | 2 630 | 2026-11-27 | Très actif (361 commits en 90 j) | Plateforme personnalisable de rapports de pentest | Étudier (inspiration) |
| [Kozea/WeasyPrint](https://github.com/Kozea/WeasyPrint) | Python | BSD-3-Clause | 9 815 | 2026-11-28 | Très actif (119 commits en 90 j) | Génération de PDF à partir de HTML/CSS | Adopter |

## 4. Ressources hors GitHub (services, API, données publiques)

| Ressource | Catégorie | Type | Faits vérifiés | Analyse et verdict |
|---|---|---|---|---|
| [Shodan](https://www.shodan.io) | A | Service commercial : moteur de recherche d'appareils exposés et API | Non vérifié en ligne dans cette passe (formules, quotas et conditions d'usage à consulter chez l'éditeur). Le SDK Python public (achillean/shodan-python) est sans activité depuis le 2024-08-05 d'après nos relevés. | Découverte passive très utilisée ; données soumises aux conditions du fournisseur. À brancher via un connecteur isolé, avec quotas et journalisation des requêtes. **Intégrer (service externe)** |
| [Censys (Plateforme et API)](https://censys.com) | A | Service commercial : données d'exposition Internet et API | Le README du SDK historique indique que les API Search v1 et v2 seront dépréciées au profit de la nouvelle Plateforme Censys, avec un nouveau SDK Python et un CLI (cencli) ; les API ASM de l'ancienne bibliothèque ne sont pas dépréciées. Dépôts vérifiés : censys/censys-sdk-python (MIT) et censys/cencli (Apache-2.0). | Concevoir le connecteur sur la nouvelle Plateforme ; formules et quotas à confirmer chez l'éditeur. **Intégrer (service externe)** |
| [Burp Suite (PortSwigger)](https://portswigger.net/burp) | D | Produit commercial : tests et scans de sécurité web | La page officielle propose les éditions Community (« Free, no license needed »), Professional, Burp AT et Burp Suite DAST ; les prix et conditions de licence détaillées n'y figurent pas. L'API d'extensions Montoya est publique mais sous la licence Burp Suite Professional (texte du dépôt PortSwigger/burp-extensions-montoya-api). | Référence des testeurs ; automatisation et licences à examiner édition par édition ; non redistribuable. **Surveiller (poste du testeur, pas une brique)** |
| [Nessus (Tenable)](https://www.tenable.com/products/nessus) | C | Produit commercial : scanner de vulnérabilités | La page officielle consultée mentionne les éditions Nessus Professional et Nessus Expert ; elle ne donne pas les limites d'une édition gratuite (aucune limite n'est affirmée ici). | Standard du marché pour comparaison ; intégration par API selon l'édition ; licence propriétaire. **Surveiller (comparaison, connecteur éventuel)** |
| [NVD, API du NIST](https://nvd.nist.gov/developers/start-here) | C | Données publiques : base nationale de vulnérabilités | Clé d'API passée dans l'en-tête apiKey ; sans clé : 5 requêtes par fenêtre glissante de 30 s ; avec clé : 50 requêtes par 30 s ; la clé est liée à une adresse e-mail ; publications du NIST dans le domaine public (titre 17 du Code des États-Unis) ; mention recommandée : « This product uses data from the NVD API but is not endorsed or certified by the NVD. » ; information sur les versions de l'API absente de la page. | Source de scores et de correspondances CPE ; prévoir une copie locale et une file respectant les limites de débit. **Adopter** |
| [CISA KEV (Known Exploited Vulnerabilities)](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) | C | Données publiques : vulnérabilités exploitées dans la nature | Catalogue « source faisant autorité » des vulnérabilités exploitées, destiné à alimenter la priorisation ; téléchargeable en CSV et JSON ; la page renvoie à un lien « License » dont le texte n'apparaît pas dans le contenu lu. | Signal de priorisation fort et simple à ingérer ; à combiner avec EPSS. **Adopter** |
| [FIRST EPSS](https://www.first.org/epss/) | C | Données publiques : probabilité d'exploitation | Modèle d'apprentissage estimant la probabilité qu'une CVE publiée soit exploitée dans les 30 jours ; score de 0 à 1 avec percentiles publié chaque jour pour chaque CVE ; accessible librement en CSV, par API et sur un dépôt GitHub ; conditions de licence absentes de la page lue. | Complète CVSS (gravité) par la probabilité d'exploitation ; ingestion quotidienne. **Adopter** |
| [MITRE ATT&CK (base de connaissances)](https://attack.mitre.org) | F | Référentiel public | Le README du dépôt attack-stix-data décrit ATT&CK comme une base de connaissances mondialement accessible de tactiques et techniques d'adversaires fondée sur des observations réelles ; la licence MITRE autorise l'usage recherche, développement et commercial avec reproduction du copyright et de la licence (texte lu). | Référentiel commun du moteur de corrélation, des rapports et de la couverture de détection. **Adopter** |
| [API OpenAI](https://platform.openai.com) | G | Service commercial : API de modèles de langage | Non vérifié en ligne dans cette passe (tarifs, rétention des données, conditions). SDK officiel vérifié : openai/openai-python (Apache-2.0). | À valider contractuellement : confidentialité des données envoyées, localisation, rétention, usage pour l'entraînement. **Intégrer (service externe, derrière une passerelle)** |
| [API Claude (Anthropic)](https://docs.anthropic.com) | G | Service commercial : API de modèles de langage | Non vérifié en ligne dans cette passe (tarifs, rétention des données, conditions). SDK officiel vérifié : anthropics/anthropic-sdk-python (Apache-2.0). | Mêmes points contractuels que pour les autres fournisseurs ; interchangeable via la passerelle de modèles. **Intégrer (service externe, derrière une passerelle)** |
| [API Gemini (Google)](https://ai.google.dev) | G | Service commercial : API de modèles de langage | Non vérifié en ligne dans cette passe (tarifs, rétention des données, conditions). SDK officiel vérifié : googleapis/python-genai (Apache-2.0). | Mêmes points contractuels ; utile pour comparer la qualité des analyses. **Intégrer (service externe, derrière une passerelle)** |
| [GitLab CI/CD](https://docs.gitlab.com/ci/) | I | Service ou logiciel : intégration et livraison continues | Non vérifié en ligne dans cette passe. | À choisir selon l'hébergeur du code ; mêmes exigences DevSecOps (analyse des dépendances, SBOM, signature, secrets). **Surveiller (choix lié à l'hébergement du code)** |
| [GitHub Actions](https://docs.github.com/actions) | I | Service : intégration et livraison continues | Non vérifié en ligne dans cette passe. | Naturel si le code est sur GitHub ; épingler les actions par empreinte et limiter les permissions du jeton. **Surveiller (choix lié à l'hébergement du code)** |
| [ProjectDiscovery (écosystème)](https://github.com/projectdiscovery) | L | Organisation GitHub : suite d'outils Go de reconnaissance et de détection | Dépôts vérifiés dans ce catalogue : subfinder, httpx, katana, naabu, nuclei, nuclei-templates, vulnx, uncover ; tous sous licence MIT d'après l'API GitHub, avec une activité récente mesurée (voir les fiches). L'offre commerciale éventuelle de l'organisation n'a pas été étudiée. | Chaîne cohérente (subfinder, httpx, katana, naabu, nuclei) à sortie JSON chaînable par flux : candidate au cœur des moteurs de reconnaissance et de vulnérabilités. **Adopter** |

Pages officielles lues le 2026-11-29 : tenable.com (Nessus), nvd.nist.gov (API NVD), first.org (EPSS), cisa.gov (KEV), portswigger.net (Burp). Les autres lignes sont marquées « non vérifié » lorsque je n'ai pas consulté la source.

## 5. Présélection provisoire des 20 projets à intégrer ou étudier (Livrable 2, à confirmer)

Provisoire : elle sera confirmée ou modifiée après la matrice comparative (Livrable 3). Critères : adéquation fonctionnelle, maintenance mesurée, licence compatible avec une exploitation commerciale, extensibilité.

| # | Projet | Verdict | Pourquoi | Réserve de licence |
|---:|---|---|---|---|
| 1 | [projectdiscovery/nuclei](https://github.com/projectdiscovery/nuclei) | Adopter | Moteur principal du Vulnerability Assessment Engine, derrière une politique de templates autorisés. | aucune |
| 2 | [projectdiscovery/subfinder](https://github.com/projectdiscovery/subfinder) | Adopter | Brique de base du module de reconnaissance passive. | aucune |
| 3 | [projectdiscovery/httpx](https://github.com/projectdiscovery/httpx) | Adopter | Brique centrale d'inventaire des services web exposés. | aucune |
| 4 | [projectdiscovery/katana](https://github.com/projectdiscovery/katana) | Adopter | Brique du moteur de sécurité web et d'inventaire d'endpoints. | aucune |
| 5 | [projectdiscovery/naabu](https://github.com/projectdiscovery/naabu) | Adopter | Remplaçant naturel de masscan et RustScan dans un pipeline Go. | aucune |
| 6 | [nmap/nmap](https://github.com/nmap/nmap) | Intégrer (outil externe, Nmap de l'opérateur, voir licence) | Brique incontournable ; l'appeler comme outil externe sans l'embarquer ni le redistribuer. | NPSL : voir §2.2 |
| 7 | [zaproxy/zaproxy](https://github.com/zaproxy/zaproxy) | Adopter | Moteur DAST open source de référence du Web Security Engine. | aucune |
| 8 | [greenbone/openvas-scanner](https://github.com/greenbone/openvas-scanner) | Intégrer (outil externe isolé) | Complément à nuclei pour le scan réseau authentifié, via la pile GVM comme service isolé. | GPL |
| 9 | [temporalio/temporal](https://github.com/temporalio/temporal) | Adopter | Choix cible de l'Automation & Orchestration Engine à partir de la phase 2. | aucune |
| 10 | [celery/celery](https://github.com/celery/celery) | Intégrer (bibliothèque et workers, option MVP) | Option MVP Python ; à remplacer par Temporal si les campagnes deviennent longues et complexes. | aucune |
| 11 | [postgres/postgres](https://github.com/postgres/postgres) | Adopter | Base de référence de la plateforme (système de vérité). | aucune |
| 12 | [pgvector/pgvector](https://github.com/pgvector/pgvector) | Adopter | Choix par défaut pour le RAG de la plateforme (une seule base à opérer). | aucune |
| 13 | [open-policy-agent/opa](https://github.com/open-policy-agent/opa) | Adopter | Cœur du contrôle de périmètre et des autorisations d'opérations sensibles. | aucune |
| 14 | [keycloak/keycloak](https://github.com/keycloak/keycloak) | Adopter | Brique d'identité de l'User Management. | aucune |
| 15 | [openbao/openbao](https://github.com/openbao/openbao) | Adopter | Solution de secrets par défaut de la plateforme. | copyleft faible |
| 16 | [gvisor/gvisor](https://github.com/gvisor/gvisor) | Adopter | Isolation par défaut des workers qui exécutent les outils. | aucune |
| 17 | [DefectDojo/django-DefectDojo](https://github.com/DefectDojo/django-DefectDojo) | Intégrer (outil externe isolé) | Candidat prioritaire pour le suivi des corrections et le tableau de bord RSSI, ou source d'inspiration. | aucune |
| 18 | [j3ssie/osmedeus](https://github.com/j3ssie/osmedeus) | Étudier (inspiration) | Meilleur point de comparaison pour notre Automation Engine ; évaluer le fork ou l'intégration plutôt que de réécrire. | aucune |
| 19 | [mitre-attack/attack-stix-data](https://github.com/mitre-attack/attack-stix-data) | Adopter (données) | Référentiel ATT&CK du moteur de corrélation et du reporting. | aucune |
| 20 | [CVEProject/cvelistV5](https://github.com/CVEProject/cvelistV5) | Adopter (données) | Référentiel CVE du moteur de corrélation, à compléter par NVD (scores), KEV et EPSS. | voir §2 |

## 6. Candidats vérifiés mais non retenus

77 dépôts ont été mesurés puis écartés ou mis de côté ; la liste complète avec la raison est dans `candidats-verifies-non-retenus.csv`. Exemples de décisions fondées sur une mesure :

- **nccgroup/ScoutSuite** : Aucun commit retrouvé sur 365 jours (dernier push il y a 432 jours). (dernier push 2025-09-23)
- **andresriancho/w3af** : Aucune activité depuis plus de trois ans. (dernier push 2023-02-22)
- **jeremylong/DependencyCheck** : Ancien emplacement archivé : le README annonce le déménagement vers dependency-check/DependencyCheck (mesuré le 2026-11-29 : 7 797 étoiles, Apache-2.0, non archivé, dernier commit 2026-11-29). Candidat pertinent (analyse de composition logicielle) à évaluer dans une passe ultérieure ; non retenu dans ce catalogue faute de fiche complète. (dernier push 2025-09-27, archivé)
- **TheHive-Project/TheHive** : Dépôt archivé : le README annonce la fin de distribution publique des versions 3 et 4 (plus maintenues) ; la génération actuelle du produit n'est pas diffusée par ce dépôt. (dernier push 2025-07-25, archivé)
- **Azure/PyRIT** : Ancien emplacement archivé : le README annonce le déménagement vers microsoft/PyRIT (mesuré le 2026-11-29 : 5 184 étoiles, MIT, non archivé, 1 304 commits depuis le 2026-08-31). Candidat pertinent (évaluation de risques des systèmes d'IA générative) à évaluer dans une passe ultérieure ; non retenu dans ce catalogue faute de fiche complète. (dernier push 2026-03-25, archivé)
- **wpscanteam/wpscan** : Sa licence exige une licence commerciale pour tout usage de commercialisation (texte lu). (dernier push 2026-11-27)
- **yyhuni/xingrin** : Le README annonce un successeur (yyhuni/lunafox, jeune, 73 étoiles) : projet en transition. (dernier push 2026-09-21)
- **0x4m4/hexstrike-ai** : Serveur MCP d'outils offensifs pour agents IA : popularité forte mais dépôt jeune et usage offensif ; non recommandé. (dernier push 2026-08-03)

## 7. Ce qui n'a pas été fait dans cette étape

- Aucune architecture, stack définitive, comparaison de plateformes, organisation d'équipes, planning ni estimation de coûts : ces livrables viennent après votre validation de ce catalogue.
- Pas de benchmark ni d'essai des outils : l'analyse repose sur les README, les textes de licence et mes connaissances générales (voir §1).
- La matrice comparative demandée (Sn1per, ReconFTW, ProjectDiscovery, Faraday, PentestGPT, ZAP, Greenbone, DefectDojo, Metasploit, Nessus) reste à produire ; les faits de base de chacune sont déjà vérifiés dans ce catalogue (sauf Nessus, produit commercial).

## 8. Questions de cadrage avant de passer à l'architecture

Les réponses changent les choix de licence et d'architecture :

1. **Modèle d'exploitation** : service SaaS que vous opérez, logiciel livré chez les clients, ou outil interne ? (Détermine ce qui est « distribué » : Nmap, AGPL, copyleft, §2.)
2. **Cible fonctionnelle prioritaire** : gestion de surface d'attaque externe, tests d'intrusion autorisés, gestion des vulnérabilités, ou les trois dès le départ ?
3. **Données et IA** : peut-on envoyer des résultats de scan à des API de modèles externes (OpenAI, Claude, Gemini), ou faut-il un hébergement privé ? (Détermine Ollama/vLLM et la passerelle de modèles.)
4. **Ressources** : taille d'équipe, budget et échéance visés pour le MVP ?
5. **Contraintes réglementaires et d'hébergement** : juridiction, souveraineté des données, certifications visées.
6. **Fonctions offensives** : exclues du MVP, ou prévues dès la phase 2 avec validation humaine ?
7. **Langage préféré** : Python, Go, ou mixte (les briques de reconnaissance les plus actives sont en Go, l'écosystème IA en Python) ?
