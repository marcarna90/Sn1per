# Livrable 1 (annexe) : fiches des 85 projets GitHub

Chaque fiche suit les 15 champs demandés. **Faits vérifiés** (champs 1 à 5, 8 à 10) : API GitHub du 2026-11-29, textes de licence lus. **Analyse** (champs 6, 7, 11 à 14) : README et connaissances générales, non vérifiées ligne à ligne. **Recommandation** (champ 15).


## A. Reconnaissance et OSINT

### amass

1. **Nom du projet** : owasp-amass/amass
2. **URL officielle GitHub** : https://github.com/owasp-amass/amass
3. **Description** (GitHub, telle quelle) : In-depth attack surface mapping and asset discovery
4. **Catégorie** : Reconnaissance et OSINT
5. **Langage** (principal détecté par GitHub) : Go
6. **Architecture technique** *(analyse)* : Outil Go en ligne de commande, collecte multi-sources passive et active ; détails d'architecture à confirmer dans la documentation de la version retenue.
7. **Fonctionnalités principales** *(analyse, README)* : Cartographie réseau de la surface d'attaque et découverte d'actifs externes par collecte d'informations ouvertes et reconnaissance active (README).
8. **Niveau de maintenance** *(calculé)* : Actif, cadence faible (4 commit(s) en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-10-25 (il y a 35 j) ; dernier push toutes branches 2026-11-29 (il y a 0 j). Étoiles : 15 574 ; créé le 2018-07-10.
10. **Licence** *(vérifiée)* : Apache-2.0 (texte : « License: Apache2.0 »). Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : Exécution en sous-processus depuis un worker, export de fichiers ; pas d'API de service vérifiée.
12. **Dépendances** *(analyse)* : Runtime Go (binaire) ; clés d'API optionnelles pour enrichir les sources ; autres dépendances à confirmer.
13. **Avantages** *(analyse)* : Projet OWASP de référence ; large couverture de sources ; communauté étendue.
14. **Limites** *(analyse)* : Cadence de commits nettement plus faible que les outils ProjectDiscovery ; GitHub ne reconnaît pas automatiquement sa licence (le texte indique Apache 2.0).
15. **Intérêt stratégique** *(recommandation)* : Moteur de découverte de sous-domaines et d'ASN, à comparer à subfinder avant de dupliquer. **Verdict : Intégrer (outil externe isolé).**

### subfinder

1. **Nom du projet** : projectdiscovery/subfinder
2. **URL officielle GitHub** : https://github.com/projectdiscovery/subfinder
3. **Description** (GitHub, telle quelle) : Fast passive subdomain enumeration tool.
4. **Catégorie** : Reconnaissance et OSINT
5. **Langage** (principal détecté par GitHub) : Go
6. **Architecture technique** *(analyse)* : Binaire Go modulaire, sources passives interrogées en parallèle ; utilisable aussi comme bibliothèque Go (README).
7. **Fonctionnalités principales** *(analyse, README)* : Sous-domaines valides issus de sources passives ; conçu pour la vitesse ; respect annoncé des licences et restrictions d'usage des sources.
8. **Niveau de maintenance** *(calculé)* : Très actif (98 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-26 (il y a 3 j) ; dernier push toutes branches 2026-11-29 (il y a 0 j). Étoiles : 14 896 ; créé le 2018-03-31.
10. **Licence** *(vérifiée)* : MIT. Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : CLI avec sortie JSON, bibliothèque Go, chaînage par flux (pipes) avec httpx, dnsx, naabu.
12. **Dépendances** *(analyse)* : Go ; clés d'API optionnelles par source.
13. **Avantages** *(analyse)* : Très actif, licence permissive, bien documenté, conçu pour l'automatisation.
14. **Limites** *(analyse)* : Passif uniquement (pas de brute-force) ; qualité dépendante des clés d'API fournies.
15. **Intérêt stratégique** *(recommandation)* : Brique de base du module de reconnaissance passive. **Verdict : Adopter.**

### assetfinder

1. **Nom du projet** : tomnomnom/assetfinder
2. **URL officielle GitHub** : https://github.com/tomnomnom/assetfinder
3. **Description** (GitHub, telle quelle) : Find domains and subdomains related to a given domain
4. **Catégorie** : Reconnaissance et OSINT
5. **Langage** (principal détecté par GitHub) : Go
6. **Architecture technique** *(analyse)* : Petit binaire Go interrogeant des sources publiques (crt.sh, certspotter, wayback, etc., d'après le README).
7. **Fonctionnalités principales** *(analyse, README)* : Découverte de domaines et sous-domaines potentiellement liés à un domaine donné.
8. **Niveau de maintenance** *(calculé)* : Inactif : aucun commit retrouvé sur 365 j, dernier push il y a 905 j
9. **Dernière activité connue** *(vérifiée)* : dernier push toutes branches 2024-06-07 (il y a 905 j). Étoiles : 3 720 ; créé le 2019-06-23.
10. **Licence** *(vérifiée)* : MIT. Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : CLI simple, sortie texte ligne à ligne.
12. **Dépendances** *(analyse)* : Go ; variables d'environnement pour certaines sources (ex. Facebook).
13. **Avantages** *(analyse)* : Très simple à intégrer ; faible empreinte.
14. **Limites** *(analyse)* : Aucune activité récente sur la branche par défaut dans nos relevés : sources probablement périmées ; pas de sortie structurée.
15. **Intérêt stratégique** *(recommandation)* : À ne pas retenir comme dépendance : fonction couverte par subfinder, mieux maintenu. **Verdict : Surveiller ou écarter.**

### httpx

1. **Nom du projet** : projectdiscovery/httpx
2. **URL officielle GitHub** : https://github.com/projectdiscovery/httpx
3. **Description** (GitHub, telle quelle) : httpx is a fast and multi-purpose HTTP toolkit that allows running multiple probes using the retryablehttp library.
4. **Catégorie** : Reconnaissance et OSINT
5. **Langage** (principal détecté par GitHub) : Go
6. **Architecture technique** *(analyse)* : Binaire Go multi-sondes (README : « multi-purpose HTTP toolkit »), fallback https vers http, entrées hôtes/URL/CIDR.
7. **Fonctionnalités principales** *(analyse, README)* : Sondes HTTP multiples, détection de technologies, options de sortie configurables ; fiabilité maintenue à fort parallélisme.
8. **Niveau de maintenance** *(calculé)* : Très actif (161 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-26 (il y a 3 j) ; dernier push toutes branches 2026-11-28 (il y a 1 j). Étoiles : 10 672 ; créé le 2020-05-28.
10. **Licence** *(vérifiée)* : MIT. Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : CLI JSON, bibliothèque Go, chaînage par flux avec subfinder/naabu/nuclei.
12. **Dépendances** *(analyse)* : Go ; accès réseau sortant ; pas de service tiers requis.
13. **Avantages** *(analyse)* : Très actif, licence permissive, standard de fait de la chaîne de reconnaissance.
14. **Limites** *(analyse)* : Trafic actif vers la cible (à encadrer par la liste d'actifs autorisés) ; sorties volumineuses.
15. **Intérêt stratégique** *(recommandation)* : Brique centrale d'inventaire des services web exposés. **Verdict : Adopter.**

### katana

1. **Nom du projet** : projectdiscovery/katana
2. **URL officielle GitHub** : https://github.com/projectdiscovery/katana
3. **Description** (GitHub, telle quelle) : A next-generation crawling and spidering framework.
4. **Catégorie** : Reconnaissance et OSINT
5. **Langage** (principal détecté par GitHub) : Go
6. **Architecture technique** *(analyse)* : Framework Go de crawling ; modes standard et headless ; contrôle de périmètre ; parsing JavaScript ; remplissage de formulaires (README).
7. **Fonctionnalités principales** *(analyse, README)* : Crawling rapide et configurable, découverte d'endpoints, classification de pages/formulaires par modèle ML téléchargé automatiquement.
8. **Niveau de maintenance** *(calculé)* : Très actif (291 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-26 (il y a 3 j) ; dernier push toutes branches 2026-11-28 (il y a 1 j). Étoiles : 17 911 ; créé le 2021-01-02.
10. **Licence** *(vérifiée)* : MIT. Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : CLI avec entrée STDIN/URL/liste et sortie STDOUT/fichier/JSON ; bibliothèque Go.
12. **Dépendances** *(analyse)* : Go ; navigateur headless pour le mode correspondant ; téléchargement d'un modèle ML au premier usage (à encadrer en environnement isolé).
13. **Avantages** *(analyse)* : Très actif ; contrôle de périmètre intégré, utile pour la conformité ; forte intégration avec nuclei.
14. **Limites** *(analyse)* : Génère un trafic soutenu ; le mode headless est coûteux en ressources ; téléchargement automatique à contrôler.
15. **Intérêt stratégique** *(recommandation)* : Brique du moteur de sécurité web et d'inventaire d'endpoints. **Verdict : Adopter.**

### uncover

1. **Nom du projet** : projectdiscovery/uncover
2. **URL officielle GitHub** : https://github.com/projectdiscovery/uncover
3. **Description** (GitHub, telle quelle) : Quickly discover exposed hosts on the internet using multiple search engines.
4. **Catégorie** : Reconnaissance et OSINT
5. **Langage** (principal détecté par GitHub) : Go
6. **Architecture technique** *(analyse)* : Wrapper Go autour des API de moteurs (README : plusieurs moteurs, plusieurs clés d'API).
7. **Fonctionnalités principales** *(analyse, README)* : Découverte d'hôtes exposés via plusieurs moteurs de recherche à la fois, conçu pour l'automatisation.
8. **Niveau de maintenance** *(calculé)* : Actif (19 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-16 (il y a 13 j) ; dernier push toutes branches 2026-11-25 (il y a 4 j). Étoiles : 3 130 ; créé le 2022-03-02.
10. **Licence** *(vérifiée)* : MIT. Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : CLI JSON, bibliothèque Go ; sortie réutilisable par httpx et nuclei.
12. **Dépendances** *(analyse)* : Go ; clés d'API (compte fournisseur) pour chaque moteur.
13. **Avantages** *(analyse)* : Évite d'écrire un connecteur par fournisseur ; actif.
14. **Limites** *(analyse)* : Dépend des quotas et conditions d'usage de chaque fournisseur ; données tierces à valider.
15. **Intérêt stratégique** *(recommandation)* : Candidat pour le connecteur « découverte passive » (Shodan, Censys, etc.). **Verdict : Intégrer (outil externe isolé).**

### theHarvester

1. **Nom du projet** : laramies/theHarvester
2. **URL officielle GitHub** : https://github.com/laramies/theHarvester
3. **Description** (GitHub, telle quelle) : E-mails, subdomains and names Harvester - OSINT
4. **Catégorie** : Reconnaissance et OSINT
5. **Langage** (principal détecté par GitHub) : Python
6. **Architecture technique** *(analyse)* : Application Python modulaire ; collecte depuis moteurs de recherche, journaux de transparence des certificats, jeux de données DNS, dépôts de code, plateformes de threat intelligence (README).
7. **Fonctionnalités principales** *(analyse, README)* : Normalise noms d'hôtes, e-mails, adresses IP, URL, ASN, personnes, fuites ; README : à utiliser uniquement sur des cibles autorisées.
8. **Niveau de maintenance** *(calculé)* : Très actif (148 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-21 (il y a 8 j) ; dernier push toutes branches 2026-11-24 (il y a 5 j). Étoiles : 18 478 ; créé le 2011-01-01.
10. **Licence** *(vérifiée)* : GPL-2.0. Lecture indicative : Copyleft : usage comme outil externe en général possible ; obligations en cas d'embarquement ou de redistribution.
11. **Possibilités d'intégration** *(analyse)* : CLI avec sorties structurées ; exécution en sous-processus.
12. **Dépendances** *(analyse)* : Python ; clés d'API optionnelles selon les sources.
13. **Avantages** *(analyse)* : Actif ; large éventail de sources ; avertissement d'usage autorisé dans le README.
14. **Limites** *(analyse)* : Licence GPL-2.0 : à examiner avant embarquement ; la collecte d'e-mails et de noms de personnes soulève des enjeux de données personnelles.
15. **Intérêt stratégique** *(recommandation)* : Brique OSINT d'identification de domaines, hôtes et e-mails, derrière un contrôle de conformité (RGPD). **Verdict : Intégrer (outil externe isolé).**

### bbot

1. **Nom du projet** : blacklanternsecurity/bbot
2. **URL officielle GitHub** : https://github.com/blacklanternsecurity/bbot
3. **Description** (GitHub, telle quelle) : The recursive internet scanner for hackers. 🧡
4. **Catégorie** : Reconnaissance et OSINT
5. **Langage** (principal détecté par GitHub) : Python
6. **Architecture technique** *(analyse)* : Framework Python orienté modules et événements, avec presets ; README indiquant des changements majeurs entre 2.x, 3.0 et 3.1.
7. **Fonctionnalités principales** *(analyse, README)* : Reconnaissance automatisée, bug bounty et gestion de surface d'attaque ; scan en temps réel avec visualisation.
8. **Niveau de maintenance** *(calculé)* : Très actif (265 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-18 (il y a 11 j) ; dernier push toutes branches 2026-11-29 (il y a 0 j). Étoiles : 11 270 ; créé le 2022-03-12.
10. **Licence** *(vérifiée)* : AGPL-3.0. Lecture indicative : Copyleft réseau : ne pas embarquer ni modifier dans un service ; outil externe isolé seulement.
11. **Possibilités d'intégration** *(analyse)* : CLI, presets et modules personnalisés ; sorties exploitables en pipeline.
12. **Dépendances** *(analyse)* : Python ; dépendances externes selon les modules.
13. **Avantages** *(analyse)* : Très actif ; architecture modulaire et récursive proche de notre besoin ; bonne source d'inspiration pour le moteur d'événements.
14. **Limites** *(analyse)* : Licence AGPL-3.0 : contraignante en cas d'embarquement ou de service réseau modifié ; ruptures de compatibilité entre versions majeures.
15. **Intérêt stratégique** *(recommandation)* : Référence d'architecture pour un moteur d'ASM par événements ; à utiliser comme outil externe isolé, jamais embarqué. **Verdict : Étudier (inspiration).**

### spiderfoot

1. **Nom du projet** : smicallef/spiderfoot
2. **URL officielle GitHub** : https://github.com/smicallef/spiderfoot
3. **Description** (GitHub, telle quelle) : SpiderFoot automates OSINT for threat intelligence and mapping your attack surface.
4. **Catégorie** : Reconnaissance et OSINT
5. **Langage** (principal détecté par GitHub) : Python
6. **Architecture technique** *(analyse)* : Application Python avec serveur web embarqué et CLI ; plus de 200 modules ; moteur de corrélation configurable en YAML (README).
7. **Fonctionnalités principales** *(analyse, README)* : Collecte et analyse OSINT depuis de nombreuses sources, interface web ou ligne de commande.
8. **Niveau de maintenance** *(calculé)* : Inactif : aucun commit retrouvé sur 365 j, dernier push il y a 230 j
9. **Dernière activité connue** *(vérifiée)* : dernier push toutes branches 2026-04-13 (il y a 230 j). Étoiles : 25 089 ; créé le 2012-04-28.
10. **Licence** *(vérifiée)* : MIT. Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : CLI, API web du serveur embarqué (à confirmer).
12. **Dépendances** *(analyse)* : Python 3 ; base locale ; clés d'API selon les modules.
13. **Avantages** *(analyse)* : Large catalogue de modules ; licence MIT ; moteur de corrélation intéressant comme modèle.
14. **Limites** *(analyse)* : Aucune activité récente sur la branche par défaut dans nos relevés (dernier push il y a plus de sept mois) ; aucune garantie de maintenance ; la collecte peut inclure des données personnelles.
15. **Intérêt stratégique** *(recommandation)* : À étudier pour son modèle de modules et de corrélation ; ne pas en dépendre sans reprise de maintenance. **Verdict : Étudier (inspiration).**

### testssl.sh

1. **Nom du projet** : testssl/testssl.sh
2. **URL officielle GitHub** : https://github.com/testssl/testssl.sh
3. **Description** (GitHub, telle quelle) : Testing TLS/SSL encryption anywhere on any port
4. **Catégorie** : Reconnaissance et OSINT
5. **Langage** (principal détecté par GitHub) : Shell
6. **Architecture technique** *(analyse)* : Script shell (testssl.sh) ; vérifie protocoles, chiffrements et défauts connus (à confirmer dans la documentation).
7. **Fonctionnalités principales** *(analyse, README)* : Contrôle des services TLS : protocoles, suites, certificats, vulnérabilités connues.
8. **Niveau de maintenance** *(calculé)* : Très actif (167 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-28 (il y a 1 j) ; dernier push toutes branches 2026-11-28 (il y a 1 j). Étoiles : 9 287 ; créé le 2014-07-01.
10. **Licence** *(vérifiée)* : GPL-2.0. Lecture indicative : Copyleft : usage comme outil externe en général possible ; obligations en cas d'embarquement ou de redistribution.
11. **Possibilités d'intégration** *(analyse)* : CLI avec sortie JSON/CSV (à confirmer) ; exécution en sous-processus.
12. **Dépendances** *(analyse)* : Bash et OpenSSL ; accès réseau vers la cible.
13. **Avantages** *(analyse)* : Référence reconnue pour l'audit TLS ; sans service tiers.
14. **Limites** *(analyse)* : Licence GPL-2.0 ; dépend du OpenSSL du système ; outil shell, moins aisé à embarquer.
15. **Intérêt stratégique** *(recommandation)* : Brique d'analyse des certificats et de la configuration TLS des services exposés. **Verdict : Intégrer (outil externe isolé).**

### censys-sdk-python

1. **Nom du projet** : censys/censys-sdk-python
2. **URL officielle GitHub** : https://github.com/censys/censys-sdk-python
3. **Description** (GitHub, telle quelle) : (aucune)
4. **Catégorie** : Reconnaissance et OSINT
5. **Langage** (principal détecté par GitHub) : Python
6. **Architecture technique** *(analyse)* : Bibliothèque Python ; le README du SDK historique renvoie vers ce nouveau SDK et vers le CLI « cencli » pour la Plateforme Censys.
7. **Fonctionnalités principales** *(analyse, README)* : Accès aux API de la Plateforme Censys depuis Python.
8. **Niveau de maintenance** *(calculé)* : Actif (15 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-20 (il y a 9 j) ; dernier push toutes branches 2026-11-20 (il y a 9 j). Étoiles : 11 ; créé le 2025-02-12.
10. **Licence** *(vérifiée)* : MIT. Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : Bibliothèque importable ; CLI officiel cencli (Go, Apache-2.0).
12. **Dépendances** *(analyse)* : Python ; compte et clé d'API Censys (service commercial).
13. **Avantages** *(analyse)* : Cible de migration officielle ; licence MIT ; activité récente.
14. **Limites** *(analyse)* : Dépôt très jeune et peu suivi (11 étoiles) : stabilité d'API à valider ; dépendance à un service commercial.
15. **Intérêt stratégique** *(recommandation)* : Base du connecteur Censys de la découverte passive, à valider par un prototype. **Verdict : Intégrer (bibliothèque).**


## L. Plateformes intégrées (concurrents et inspirations)

### Sn1per

1. **Nom du projet** : 1N3/Sn1per
2. **URL officielle GitHub** : https://github.com/1N3/Sn1per
3. **Description** (GitHub, telle quelle) : Automated penetration testing & attack surface management platform. Recon, scan, exploit, report - 600+ exploits, 90+ integrations, 10K+ detections.
4. **Catégorie** : Plateformes intégrées (concurrents et inspirations)
5. **Langage** (principal détecté par GitHub) : Shell
6. **Architecture technique** *(analyse)* : Orchestrateur en scripts shell (script principal et 30 modes dans le dépôt local) qui pilote des outils tiers.
7. **Fonctionnalités principales** *(analyse, README)* : Modes NORMAL, STEALTH, FLYOVER, AIRSTRIKE, NUKE, DISCOVER, WEB, VULNSCAN, etc. ; rapports ; intégrations annoncées : Burp Professional, ZAP, Shodan, Censys, Hunter.io, Metasploit, Nessus, OpenVAS/GVM, Slack, WPScan, scans planifiés (README local).
8. **Niveau de maintenance** *(calculé)* : Actif, cadence faible (2 commit(s) en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-23 (il y a 6 j) ; dernier push toutes branches 2026-11-23 (il y a 6 j). Étoiles : 11 592 ; créé le 2015-09-06.
10. **Licence** *(vérifiée)* : EULA Sn1per Community Edition : interdit de créer un produit ou service à partir du code (clause 3) et de rebaptiser (clause 2). Lecture indicative : Conditions particulières : lecture attentive du texte et avis juridique avant usage.
11. **Possibilités d'intégration** *(analyse)* : Sous-processus uniquement ; aucune API de service.
12. **Dépendances** *(analyse)* : Bash et de nombreux outils externes ; installation lourde.
13. **Avantages** *(analyse)* : Couverture fonctionnelle étendue ; vocabulaire de modes éprouvé.
14. **Limites** *(analyse)* : LICENCE (texte du dépôt) : la clause (3) interdit de créer un produit ou service à partir d'une partie du code, payant ou gratuit ; la clause (2) interdit de le rebaptiser. Architecture shell difficile à industrialiser.
15. **Intérêt stratégique** *(recommandation)* : S'inspirer des fonctions, pas du code. Toute réutilisation de code ou de marque serait incompatible avec un produit commercial. **Verdict : Étudier (inspiration).**

### reconftw

1. **Nom du projet** : six2dez/reconftw
2. **URL officielle GitHub** : https://github.com/six2dez/reconftw
3. **Description** (GitHub, telle quelle) : reconFTW is a tool designed to perform automated recon on a target domain by running the best set of tools to perform scanning and finding out vulnerabilities
4. **Catégorie** : Plateformes intégrées (concurrents et inspirations)
5. **Langage** (principal détecté par GitHub) : Shell
6. **Architecture technique** *(analyse)* : Script shell orchestrant de nombreux outils ; conception modulaire, options de configuration étendues, scan distribué via AX Framework (README).
7. **Fonctionnalités principales** *(analyse, README)* : Énumération de sous-domaines, scans de vulnérabilités, OSINT et plus, sur un domaine cible.
8. **Niveau de maintenance** *(calculé)* : Actif (14 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-10-29 (il y a 31 j) ; dernier push toutes branches 2026-11-02 (il y a 27 j). Étoiles : 8 420 ; créé le 2020-12-30.
10. **Licence** *(vérifiée)* : MIT. Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : Sous-processus ; configuration par fichier.
12. **Dépendances** *(analyse)* : Bash et une longue liste d'outils externes.
13. **Avantages** *(analyse)* : Licence MIT ; couverture large ; bon catalogue de chaînes d'outils.
14. **Limites** *(analyse)* : Architecture monolithique en shell ; peu de garde-fous de périmètre ; dépendances nombreuses.
15. **Intérêt stratégique** *(recommandation)* : Source d'idées de chaînage d'outils ; non réutilisable comme cœur de plateforme. **Verdict : Étudier (inspiration).**

### osmedeus

1. **Nom du projet** : j3ssie/osmedeus
2. **URL officielle GitHub** : https://github.com/j3ssie/osmedeus
3. **Description** (GitHub, telle quelle) : A Modern Orchestration Engine for Security
4. **Catégorie** : Plateformes intégrées (concurrents et inspirations)
5. **Langage** (principal détecté par GitHub) : Go
6. **Architecture technique** *(analyse)* : Moteur Go ; workflows YAML lisibles et auditables, composés de modules, exécutables sur l'hôte, en Docker ou via SSH ; gestion chiffrée des données et des identifiants, exécution isolée (README).
7. **Fonctionnalités principales** *(analyse, README)* : Orchestration de pipelines de reconnaissance et de scan par workflows déclaratifs.
8. **Niveau de maintenance** *(calculé)* : Actif (28 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-25 (il y a 4 j) ; dernier push toutes branches 2026-11-25 (il y a 4 j). Étoiles : 6 676 ; créé le 2018-11-10.
10. **Licence** *(vérifiée)* : MIT. Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : Workflows YAML, CLI ; API à confirmer dans la documentation.
12. **Dépendances** *(analyse)* : Go ; Docker ou SSH selon le mode d'exécution.
13. **Avantages** *(analyse)* : Licence MIT ; actif (28 commits en 90 jours) ; approche déclarative et exécution isolée proches de nos besoins.
14. **Limites** *(analyse)* : Gouvernance et nombre de mainteneurs à vérifier ; couplé à ses propres conventions de workflow.
15. **Intérêt stratégique** *(recommandation)* : Meilleur point de comparaison pour notre Automation Engine ; évaluer le fork ou l'intégration plutôt que de réécrire. **Verdict : Étudier (inspiration).**

### rengine

1. **Nom du projet** : yogeshojha/rengine
2. **URL officielle GitHub** : https://github.com/yogeshojha/rengine
3. **Description** (GitHub, telle quelle) : reNgine is an automated reconnaissance framework for web applications with a focus on highly configurable streamlined recon process via Engines, recon data correlation and organization, continuous monitoring, backed by a database, and simple yet intuitive User Interface. reNgine makes it easy for penetration testers to gather reconnaissance with minimal configuration and with the help of reNgine's correlation, it just makes recon effortless.
4. **Catégorie** : Plateformes intégrées (concurrents et inspirations)
5. **Langage** (principal détecté par GitHub) : HTML
6. **Architecture technique** *(analyse)* : Application web (Django à confirmer) ; README annonçant la version 2.2.0 avec import de programmes HackerOne, notifications, Chaos comme source de sous-domaines.
7. **Fonctionnalités principales** *(analyse, README)* : Reconnaissance web automatisée avec interface, intégration de nuclei et de patterns gf.
8. **Niveau de maintenance** *(calculé)* : Actif d'après les PR fusionnées (1 en 90 j) ; commits non retrouvés par la recherche
9. **Dernière activité connue** *(vérifiée)* : dernière PR fusionnée 2026-11-20 ; dernier push toutes branches 2026-11-20 (il y a 9 j). Étoiles : 8 965 ; créé le 2020-05-03.
10. **Licence** *(vérifiée)* : GPL-3.0. Lecture indicative : Copyleft : usage comme outil externe en général possible ; obligations en cas d'embarquement ou de redistribution.
11. **Possibilités d'intégration** *(analyse)* : Interface web et API (à confirmer).
12. **Dépendances** *(analyse)* : Docker Compose et services associés (à confirmer).
13. **Avantages** *(analyse)* : Interface complète ; large communauté.
14. **Limites** *(analyse)* : Licence GPL-3.0 ; le langage principal affiché par GitHub (HTML) est trompeur ; orientation bug bounty plus que gouvernance d'entreprise ; commits non indexés par la recherche GitHub, activité à confirmer par les PR fusionnées.
15. **Intérêt stratégique** *(recommandation)* : Source d'inspiration UX et de modèle de données de scan ; pas de dépendance. **Verdict : Étudier (inspiration).**

### rekono

1. **Nom du projet** : pablosnt/rekono
2. **URL officielle GitHub** : https://github.com/pablosnt/rekono
3. **Description** (GitHub, telle quelle) : Offensive security platform that automates attack surface discovery and vulnerability management
4. **Catégorie** : Plateformes intégrées (concurrents et inspirations)
5. **Langage** (principal détecté par GitHub) : Python
6. **Architecture technique** *(analyse)* : Application Python (Django à confirmer) enchaînant outils de recon, énumération de ports et services, outils ciblés, recherche d'exploits publics (README).
7. **Fonctionnalités principales** *(analyse, README)* : Automatise la séquence de début d'évaluation et conserve les résultats.
8. **Niveau de maintenance** *(calculé)* : Actif, cadence faible (8 commit(s) en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-09-27 (il y a 63 j) ; dernier push toutes branches 2026-11-29 (il y a 0 j). Étoiles : 631 ; créé le 2021-09-15.
10. **Licence** *(vérifiée)* : GPL-3.0. Lecture indicative : Copyleft : usage comme outil externe en général possible ; obligations en cas d'embarquement ou de redistribution.
11. **Possibilités d'intégration** *(analyse)* : Interface web et API (à confirmer).
12. **Dépendances** *(analyse)* : Docker et outils externes.
13. **Avantages** *(analyse)* : Modèle de pipeline « outils vers résultats » ; projet actif (créé en 2021).
14. **Limites** *(analyse)* : Licence GPL-3.0 ; petite communauté ; recherche d'exploits publics à encadrer.
15. **Intérêt stratégique** *(recommandation)* : Référence de conception de pipeline ; l'étape d'exploit doit rester sous validation humaine chez nous. **Verdict : Étudier (inspiration).**

### Nettacker

1. **Nom du projet** : OWASP/Nettacker
2. **URL officielle GitHub** : https://github.com/OWASP/Nettacker
3. **Description** (GitHub, telle quelle) : Automated Penetration Testing Framework - Open-Source Vulnerability Scanner - Vulnerability Management
4. **Catégorie** : Plateformes intégrées (concurrents et inspirations)
5. **Langage** (principal détecté par GitHub) : Python
6. **Architecture technique** *(analyse)* : Application Python en ligne de commande et API ; modules de scan et d'attaque, README rappelant l'usage autorisé uniquement.
7. **Fonctionnalités principales** *(analyse, README)* : Collecte d'informations et scan de vulnérabilités automatisés, rapports.
8. **Niveau de maintenance** *(calculé)* : Très actif (35 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-28 (il y a 1 j) ; dernier push toutes branches 2026-11-28 (il y a 1 j). Étoiles : 5 769 ; créé le 2017-04-21.
10. **Licence** *(vérifiée)* : Apache-2.0. Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : CLI et API (à confirmer dans la documentation).
12. **Dépendances** *(analyse)* : Python ; base de données locale (à confirmer).
13. **Avantages** *(analyse)* : Licence Apache-2.0 ; projet OWASP ; actif ; concept proche de Sn1per mais en Python.
14. **Limites** *(analyse)* : Moins répandu que nuclei pour la détection ; profondeur de modules à évaluer.
15. **Intérêt stratégique** *(recommandation)* : Candidat à étudier comme alternative Python permissive à un orchestrateur monolithique. **Verdict : Étudier (inspiration).**


## B. Découverte réseau et scan

### nmap

1. **Nom du projet** : nmap/nmap
2. **URL officielle GitHub** : https://github.com/nmap/nmap
3. **Description** (GitHub, telle quelle) : Nmap - the Network Mapper. Github mirror of official SVN repository.
4. **Catégorie** : Découverte réseau et scan
5. **Langage** (principal détecté par GitHub) : C
6. **Architecture technique** *(analyse)* : Programme C/C++ avec moteur de scripts (NSE) ; sorties XML exploitables.
7. **Fonctionnalités principales** *(analyse, README)* : Scan de ports, détection de services et de systèmes, scripts de découverte et de vulnérabilités.
8. **Niveau de maintenance** *(calculé)* : Très actif (140 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-29 (il y a 0 j) ; dernier push toutes branches 2026-11-29 (il y a 0 j). Étoiles : 14 124 ; créé le 2012-03-09.
10. **Licence** *(vérifiée)* : NPSL 0.95 : licence personnalisée basée sur la GPLv2 mais incompatible avec elle ; licence commerciale OEM pour redistribuer. Lecture indicative : Conditions particulières : lecture attentive du texte et avis juridique avant usage.
11. **Possibilités d'intégration** *(analyse)* : Sous-processus avec sortie XML ; nombreuses bibliothèques d'analyse de ces sorties.
12. **Dépendances** *(analyse)* : Bibliothèques réseau système ; privilèges pour certains scans.
13. **Avantages** *(analyse)* : Standard universel ; très actif ; écosystème de scripts.
14. **Limites** *(analyse)* : Licence personnalisée : « basée sur la GPLv2 mais incompatible avec elle » ; licence commerciale requise pour redistribuer la technologie dans un produit (README).
15. **Intérêt stratégique** *(recommandation)* : Brique incontournable ; l'appeler comme outil externe sans l'embarquer ni le redistribuer. **Verdict : Intégrer (outil externe, Nmap de l'opérateur, voir licence).**

### masscan

1. **Nom du projet** : robertdavidgraham/masscan
2. **URL officielle GitHub** : https://github.com/robertdavidgraham/masscan
3. **Description** (GitHub, telle quelle) : TCP port scanner, spews SYN packets asynchronously, scanning entire Internet in under 5 minutes.
4. **Catégorie** : Découverte réseau et scan
5. **Langage** (principal détecté par GitHub) : C
6. **Architecture technique** *(analyse)* : Programme C avec pile TCP/IP propre, usage proche de nmap (README).
7. **Fonctionnalités principales** *(analyse, README)* : Scan de ports à l'échelle d'Internet ; le README annonce plus de 10 millions de paquets par seconde depuis une machine.
8. **Niveau de maintenance** *(calculé)* : Actif, cadence faible (2 commit(s) en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-10-05 (il y a 55 j) ; dernier push toutes branches 2026-10-05 (il y a 55 j). Étoiles : 26 196 ; créé le 2013-07-28.
10. **Licence** *(vérifiée)* : AGPL-3.0. Lecture indicative : Copyleft réseau : ne pas embarquer ni modifier dans un service ; outil externe isolé seulement.
11. **Possibilités d'intégration** *(analyse)* : CLI avec sortie XML/JSON/liste ; sous-processus.
12. **Dépendances** *(analyse)* : C ; privilèges réseau ; bibliothèque de capture selon la plateforme.
13. **Avantages** *(analyse)* : Très rapide pour de grands périmètres.
14. **Limites** *(analyse)* : Licence AGPL-3.0 ; très bruyant : limitation de débit obligatoire ; détection de services limitée.
15. **Intérêt stratégique** *(recommandation)* : Réservé aux grands inventaires autorisés, avec plafond de débit imposé par la plateforme. **Verdict : Intégrer (outil externe isolé, AGPL, débit plafonné).**

### naabu

1. **Nom du projet** : projectdiscovery/naabu
2. **URL officielle GitHub** : https://github.com/projectdiscovery/naabu
3. **Description** (GitHub, telle quelle) : A fast port scanner written in go with a focus on reliability and simplicity. Designed to be used in combination with other tools for attack surface discovery in bug bounties and pentests
4. **Catégorie** : Découverte réseau et scan
5. **Langage** (principal détecté par GitHub) : Go
6. **Architecture technique** *(analyse)* : Binaire Go ; scans SYN, CONNECT et UDP ; intégration nmap ; exclusion CDN/WAF (README).
7. **Fonctionnalités principales** *(analyse, README)* : Liste des ports ouverts de façon rapide et fiable sur un ou plusieurs hôtes.
8. **Niveau de maintenance** *(calculé)* : Très actif (98 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-28 (il y a 1 j) ; dernier push toutes branches 2026-11-28 (il y a 1 j). Étoiles : 6 418 ; créé le 2020-01-21.
10. **Licence** *(vérifiée)* : MIT. Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : CLI JSON, bibliothèque Go ; chaînage avec httpx et nmap.
12. **Dépendances** *(analyse)* : Go ; bibliothèque de capture pour le mode SYN ; privilèges.
13. **Avantages** *(analyse)* : Licence permissive ; très actif ; cohérent avec le reste de la chaîne ProjectDiscovery.
14. **Limites** *(analyse)* : Précision moindre que nmap sur les services ; mode SYN nécessitant des privilèges.
15. **Intérêt stratégique** *(recommandation)* : Remplaçant naturel de masscan et RustScan dans un pipeline Go. **Verdict : Adopter.**

### RustScan

1. **Nom du projet** : bee-san/RustScan
2. **URL officielle GitHub** : https://github.com/bee-san/RustScan
3. **Description** (GitHub, telle quelle) : 🤖 The Modern Port Scanner 🤖
4. **Catégorie** : Découverte réseau et scan
5. **Langage** (principal détecté par GitHub) : Rust
6. **Architecture technique** *(analyse)* : Programme Rust ; exécute des scripts et délègue l'analyse détaillée à nmap (README).
7. **Fonctionnalités principales** *(analyse, README)* : Découverte de ports en quelques secondes, intégration de scripts.
8. **Niveau de maintenance** *(calculé)* : Très actif (57 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-04 (il y a 25 j) ; dernier push toutes branches 2026-11-04 (il y a 25 j). Étoiles : 20 856 ; créé le 2020-07-11.
10. **Licence** *(vérifiée)* : GPL-3.0. Lecture indicative : Copyleft : usage comme outil externe en général possible ; obligations en cas d'embarquement ou de redistribution.
11. **Possibilités d'intégration** *(analyse)* : CLI ; sous-processus.
12. **Dépendances** *(analyse)* : Rust ; nmap installé.
13. **Avantages** *(analyse)* : Rapide ; simple.
14. **Limites** *(analyse)* : Licence GPL-3.0 ; doublonne naabu ; valeur ajoutée surtout en usage manuel.
15. **Intérêt stratégique** *(recommandation)* : Redondant : ne pas intégrer en présence de naabu. **Verdict : Surveiller ou écarter.**


## C. Évaluation des vulnérabilités et données de vulnérabilités

### nuclei

1. **Nom du projet** : projectdiscovery/nuclei
2. **URL officielle GitHub** : https://github.com/projectdiscovery/nuclei
3. **Description** (GitHub, telle quelle) : Nuclei is a fast, customizable vulnerability scanner powered by the global security community and built on a simple YAML-based DSL, enabling collaboration to tackle trending vulnerabilities on the internet. It helps you find vulnerabilities in your applications, APIs, networks, DNS, and cloud configurations.
4. **Catégorie** : Évaluation des vulnérabilités et données de vulnérabilités
5. **Langage** (principal détecté par GitHub) : Go
6. **Architecture technique** *(analyse)* : Moteur Go exécutant des templates YAML décrivant des requêtes et des conditions de détection (README).
7. **Fonctionnalités principales** *(analyse, README)* : Scanner de vulnérabilités et de mauvaises configurations pilotable par modèles ; modèles personnalisables.
8. **Niveau de maintenance** *(calculé)* : Très actif (893 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-26 (il y a 3 j) ; dernier push toutes branches 2026-11-26 (il y a 3 j). Étoiles : 33 431 ; créé le 2020-04-03.
10. **Licence** *(vérifiée)* : MIT. Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : CLI avec sortie JSON, bibliothèque Go, intégration native avec httpx/katana/naabu.
12. **Dépendances** *(analyse)* : Go ; dépôt de templates (nuclei-templates) ; accès réseau vers la cible.
13. **Avantages** *(analyse)* : Très actif ; licence MIT ; excellent rapport couverture/effort ; extensible par templates internes.
14. **Limites** *(analyse)* : Résultats à vérifier (faux positifs possibles malgré les promesses du README) ; certains templates sont intrusifs : il faut filtrer par sévérité et type ; vérification non destructive à imposer.
15. **Intérêt stratégique** *(recommandation)* : Moteur principal du Vulnerability Assessment Engine, derrière une politique de templates autorisés. **Verdict : Adopter.**

### nuclei-templates

1. **Nom du projet** : projectdiscovery/nuclei-templates
2. **URL officielle GitHub** : https://github.com/projectdiscovery/nuclei-templates
3. **Description** (GitHub, telle quelle) : Community curated list of templates for the nuclei engine to find security vulnerabilities.
4. **Catégorie** : Évaluation des vulnérabilités et données de vulnérabilités
5. **Langage** (principal détecté par GitHub) : JavaScript
6. **Architecture technique** *(analyse)* : Dépôt de fichiers YAML organisés par catégories, consommé par nuclei (README).
7. **Fonctionnalités principales** *(analyse, README)* : Détections communautaires et de l'équipe, mises à jour continuellement.
8. **Niveau de maintenance** *(calculé)* : Très actif (3 863 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-29 (il y a 0 j) ; dernier push toutes branches 2026-11-29 (il y a 0 j). Étoiles : 13 435 ; créé le 2020-04-04.
10. **Licence** *(vérifiée)* : MIT. Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : Clonage régulier ou mise à jour par nuclei ; signature et filtrage à prévoir.
12. **Dépendances** *(analyse)* : Moteur nuclei.
13. **Avantages** *(analyse)* : Couverture CVE et configurations très large ; mises à jour fréquentes.
14. **Limites** *(analyse)* : Contenu tiers à auditer avant exécution en production (risque de chaîne d'approvisionnement) ; certains templates sont actifs ou intrusifs.
15. **Intérêt stratégique** *(recommandation)* : Source de détections, à passer par une liste blanche de templates relue. **Verdict : Adopter (contenu tiers à auditer).**

### vulnx

1. **Nom du projet** : projectdiscovery/vulnx
2. **URL officielle GitHub** : https://github.com/projectdiscovery/vulnx
3. **Description** (GitHub, telle quelle) : Modern CLI for exploring vulnerability data with powerful search, filtering, and analysis capabilities.
4. **Catégorie** : Évaluation des vulnérabilités et données de vulnérabilités
5. **Langage** (principal détecté par GitHub) : Go
6. **Architecture technique** *(analyse)* : CLI Go interrogeant l'API hébergée api.securitycontext.com, sans clé d'API requise (README).
7. **Fonctionnalités principales** *(analyse, README)* : Recherche, filtrage et analyse de CVE ; ne couvre que les enregistrements CVE.
8. **Niveau de maintenance** *(calculé)* : Très actif (61 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-25 (il y a 4 j) ; dernier push toutes branches 2026-11-25 (il y a 4 j). Étoiles : 2 763 ; créé le 2023-10-02.
10. **Licence** *(vérifiée)* : MIT. Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : CLI ; possibilité de pointer vers un déploiement interne.
12. **Dépendances** *(analyse)* : Go ; service tiers hébergé (SecurityContext) ; variable VULNX_API_URL pour un autre déploiement.
13. **Avantages** *(analyse)* : Pratique pour l'enrichissement CVE ; licence MIT.
14. **Limites** *(analyse)* : Dépendance à une API tierce : confidentialité et disponibilité à évaluer ; ancien nom (cvemap) redirigé.
15. **Intérêt stratégique** *(recommandation)* : À étudier ; privilégier NVD, KEV et EPSS directement pour la souveraineté des données. **Verdict : Étudier (inspiration).**

### openvas-scanner

1. **Nom du projet** : greenbone/openvas-scanner
2. **URL officielle GitHub** : https://github.com/greenbone/openvas-scanner
3. **Description** (GitHub, telle quelle) : This repository contains the scanner component for Greenbone Community Edition.
4. **Catégorie** : Évaluation des vulnérabilités et données de vulnérabilités
5. **Langage** (principal détecté par GitHub) : Rust
6. **Architecture technique** *(analyse)* : Moteur de scan exécutant un flux de tests (VT) régulièrement mis à jour, utilisé aussi dans les appliances Greenbone (README) ; repo en Rust d'après GitHub.
7. **Fonctionnalités principales** *(analyse, README)* : Scan de vulnérabilités réseau authentifié et non authentifié via un flux de tests.
8. **Niveau de maintenance** *(calculé)* : Très actif (302 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-26 (il y a 3 j) ; dernier push toutes branches 2026-11-27 (il y a 2 j). Étoiles : 4 968 ; créé le 2018-01-22.
10. **Licence** *(vérifiée)* : GPL-2.0. Lecture indicative : Copyleft : usage comme outil externe en général possible ; obligations en cas d'embarquement ou de redistribution.
11. **Possibilités d'intégration** *(analyse)* : Protocole GMP/XML via gvmd ; bibliothèques clientes.
12. **Dépendances** *(analyse)* : Pile GVM complète (gvmd, base, flux de tests) ; installation lourde.
13. **Avantages** *(analyse)* : Large base de tests ; solution open source la plus proche des scanners commerciaux.
14. **Limites** *(analyse)* : Licence GPL-2.0 ; déploiement et maintenance lourds ; flux de tests communautaire distinct du flux entreprise (conditions à vérifier auprès de Greenbone).
15. **Intérêt stratégique** *(recommandation)* : Complément à nuclei pour le scan réseau authentifié, via la pile GVM comme service isolé. **Verdict : Intégrer (outil externe isolé).**

### gvmd

1. **Nom du projet** : greenbone/gvmd
2. **URL officielle GitHub** : https://github.com/greenbone/gvmd
3. **Description** (GitHub, telle quelle) : Greenbone Vulnerability Manager - The database backend for the Greenbone Community Edition
4. **Catégorie** : Évaluation des vulnérabilités et données de vulnérabilités
5. **Langage** (principal détecté par GitHub) : C
6. **Architecture technique** *(analyse)* : Service intermédiaire entre scanners et clients, stockage des configurations et résultats ; accès par un protocole XML (README).
7. **Fonctionnalités principales** *(analyse, README)* : Gestion des tâches, cibles, rapports et résultats Greenbone.
8. **Niveau de maintenance** *(calculé)* : Très actif (251 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-26 (il y a 3 j) ; dernier push toutes branches 2026-11-28 (il y a 1 j). Étoiles : 381 ; créé le 2018-01-28.
10. **Licence** *(vérifiée)* : AGPL-3.0. Lecture indicative : Copyleft réseau : ne pas embarquer ni modifier dans un service ; outil externe isolé seulement.
11. **Possibilités d'intégration** *(analyse)* : Protocole GMP (XML) ; clients python-gvm.
12. **Dépendances** *(analyse)* : Base PostgreSQL, scanner OpenVAS, flux de tests.
13. **Avantages** *(analyse)* : Interface programmatique stable pour piloter OpenVAS.
14. **Limites** *(analyse)* : Licence AGPL-3.0 : à n'exécuter que comme service isolé, sans l'embarquer ; pile à plusieurs composants.
15. **Intérêt stratégique** *(recommandation)* : Point d'intégration pour piloter OpenVAS depuis notre orchestrateur. **Verdict : Intégrer (service isolé, AGPL).**

### nikto

1. **Nom du projet** : sullo/nikto
2. **URL officielle GitHub** : https://github.com/sullo/nikto
3. **Description** (GitHub, telle quelle) : Nikto web server scanner
4. **Catégorie** : Évaluation des vulnérabilités et données de vulnérabilités
5. **Langage** (principal détecté par GitHub) : Perl
6. **Architecture technique** *(analyse)* : Script Perl ; vérifications de configurations et fichiers dangereux (README).
7. **Fonctionnalités principales** *(analyse, README)* : Détection de mauvaises configurations de serveurs web.
8. **Niveau de maintenance** *(calculé)* : Actif d'après les PR fusionnées (1 en 90 j) ; commits non retrouvés par la recherche
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-08-15 (il y a 106 j) ; dernière PR fusionnée 2026-11-13 ; dernier push toutes branches 2026-11-15 (il y a 14 j). Étoiles : 10 892 ; créé le 2012-11-24.
10. **Licence** *(vérifiée)* : GPL-3.0 pour le code ; fichiers de base de données hors GPL, distribuables uniquement avec Nikto (COPYING). Lecture indicative : Conditions particulières : lecture attentive du texte et avis juridique avant usage.
11. **Possibilités d'intégration** *(analyse)* : CLI, sorties CSV/JSON/XML ; sous-processus.
12. **Dépendances** *(analyse)* : Perl ; accès réseau vers la cible.
13. **Avantages** *(analyse)* : Simple ; connu ; code sous GPL-3.0.
14. **Limites** *(analyse)* : Les fichiers de base de données ne sont pas sous GPL : ils ne peuvent être distribués qu'avec le paquet officiel et uniquement pour Nikto (COPYING) ; politique d'usage commercial publiée par l'auteur. Très bruyant, détection moderne limitée.
15. **Intérêt stratégique** *(recommandation)* : Complément de bas niveau pour l'inventaire de configurations web ; faible priorité. **Verdict : Surveiller ou écarter.**

### trivy

1. **Nom du projet** : aquasecurity/trivy
2. **URL officielle GitHub** : https://github.com/aquasecurity/trivy
3. **Description** (GitHub, telle quelle) : Find vulnerabilities, misconfigurations, secrets, SBOM in containers, Kubernetes, code repositories, clouds and more
4. **Catégorie** : Évaluation des vulnérabilités et données de vulnérabilités
5. **Langage** (principal détecté par GitHub) : Go
6. **Architecture technique** *(analyse)* : Binaire Go ; analyse d'images, systèmes de fichiers, dépôts et configurations (README).
7. **Fonctionnalités principales** *(analyse, README)* : Détection de vulnérabilités, mauvaises configurations, secrets et SBOM.
8. **Niveau de maintenance** *(calculé)* : Très actif (183 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-27 (il y a 2 j) ; dernier push toutes branches 2026-11-27 (il y a 2 j). Étoiles : 39 876 ; créé le 2019-04-11.
10. **Licence** *(vérifiée)* : Apache-2.0. Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : CLI JSON/SARIF/CycloneDX ; mode serveur ; intégration CI.
12. **Dépendances** *(analyse)* : Go ; bases de vulnérabilités téléchargées ; accès réseau pour les mises à jour.
13. **Avantages** *(analyse)* : Licence Apache-2.0 ; très répandu ; couvre l'analyse de notre propre chaîne de livraison.
14. **Limites** *(analyse)* : Périmètre « artefacts » plutôt que « surface externe » ; bases à héberger pour fonctionner hors ligne.
15. **Intérêt stratégique** *(recommandation)* : Utile à la plateforme elle-même (analyse des images) et pour un module cloud/conteneurs futur. **Verdict : Intégrer (outil externe isolé).**

### cvelistV5

1. **Nom du projet** : CVEProject/cvelistV5
2. **URL officielle GitHub** : https://github.com/CVEProject/cvelistV5
3. **Description** (GitHub, telle quelle) : CVE cache of the official CVE List in CVE JSON 5 format
4. **Catégorie** : Évaluation des vulnérabilités et données de vulnérabilités
5. **Langage** (principal détecté par GitHub) : -
6. **Architecture technique** *(analyse)* : Dépôt de données JSON des enregistrements CVE mis à jour en continu ; notes de normalisation des dates dans le README.
7. **Fonctionnalités principales** *(analyse, README)* : Source officielle des identifiants et descriptions CVE.
8. **Niveau de maintenance** *(calculé)* : Très actif (437 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-29 (il y a 0 j) ; dernier push toutes branches 2026-11-29 (il y a 0 j). Étoiles : 3 338 ; créé le 2022-02-08.
10. **Licence** *(vérifiée)* : Aucun fichier de licence dans le dépôt : conditions d'utilisation CVE à lire. Lecture indicative : Conditions particulières : lecture attentive du texte et avis juridique avant usage.
11. **Possibilités d'intégration** *(analyse)* : Clonage ou téléchargement périodique ; import en base.
12. **Dépendances** *(analyse)* : Aucune (données) ; volume important.
13. **Avantages** *(analyse)* : Source primaire ; format structuré ; réplicable en interne.
14. **Limites** *(analyse)* : Données brutes sans priorisation ; aucun fichier de licence dans le dépôt : lire les conditions d'utilisation CVE avant redistribution.
15. **Intérêt stratégique** *(recommandation)* : Référentiel CVE du moteur de corrélation, à compléter par NVD (scores), KEV et EPSS. **Verdict : Adopter (données).**

### vulnrichment

1. **Nom du projet** : cisagov/vulnrichment
2. **URL officielle GitHub** : https://github.com/cisagov/vulnrichment
3. **Description** (GitHub, telle quelle) : A repo to conduct vulnerability enrichment.
4. **Catégorie** : Évaluation des vulnérabilités et données de vulnérabilités
5. **Langage** (principal détecté par GitHub) : -
6. **Architecture technique** *(analyse)* : Dépôt public de l'enrichissement des CVE par le conteneur ADP de la CISA (README).
7. **Fonctionnalités principales** *(analyse, README)* : Ajoute des points de décision clés aux CVE récentes évaluées par la CISA.
8. **Niveau de maintenance** *(calculé)* : Très actif (1 241 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-29 (il y a 0 j) ; dernier push toutes branches 2026-11-29 (il y a 0 j). Étoiles : 893 ; créé le 2024-04-24.
10. **Licence** *(vérifiée)* : CC0-1.0. Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : Jointure avec cvelistV5 par identifiant CVE.
12. **Dépendances** *(analyse)* : Données CVE.
13. **Avantages** *(analyse)* : Aide à la priorisation ; source gouvernementale ; dépôt versé au domaine public (CC0-1.0).
14. **Limites** *(analyse)* : Couverture partielle des CVE ; format propre à l'ADP.
15. **Intérêt stratégique** *(recommandation)* : Signal de priorisation pour le Risk Correlation Engine, avec KEV et EPSS. **Verdict : Intégrer (données).**


## D. Sécurité des applications web

### zaproxy

1. **Nom du projet** : zaproxy/zaproxy
2. **URL officielle GitHub** : https://github.com/zaproxy/zaproxy
3. **Description** (GitHub, telle quelle) : The ZAP by Checkmarx Core project
4. **Catégorie** : Sécurité des applications web
5. **Langage** (principal détecté par GitHub) : Java
6. **Architecture technique** *(analyse)* : Application Java avec API REST, modes de scan automatisés et extensions ; README : « by Checkmarx ».
7. **Fonctionnalités principales** *(analyse, README)* : Scan actif et passif d'applications web, automatisation, rapports.
8. **Niveau de maintenance** *(calculé)* : Très actif (117 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-27 (il y a 2 j) ; dernier push toutes branches 2026-11-27 (il y a 2 j). Étoiles : 16 320 ; créé le 2015-06-03.
10. **Licence** *(vérifiée)* : Apache-2.0. Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : API REST, images Docker, plugins CI.
12. **Dépendances** *(analyse)* : Java ; Docker pour l'exécution automatisée.
13. **Avantages** *(analyse)* : Licence Apache-2.0 ; très actif ; large communauté ; automatisable.
14. **Limites** *(analyse)* : Scan actif intrusif : à limiter aux cibles autorisées ; le README indique « by Checkmarx » : suivre la gouvernance.
15. **Intérêt stratégique** *(recommandation)* : Moteur DAST open source de référence du Web Security Engine. **Verdict : Adopter.**

### wapiti

1. **Nom du projet** : wapiti-scanner/wapiti
2. **URL officielle GitHub** : https://github.com/wapiti-scanner/wapiti
3. **Description** (GitHub, telle quelle) : Web vulnerability scanner written in Python3
4. **Catégorie** : Sécurité des applications web
5. **Langage** (principal détecté par GitHub) : Python
6. **Architecture technique** *(analyse)* : Application Python distribuée par PyPI ; modules d'attaque configurables (README).
7. **Fonctionnalités principales** *(analyse, README)* : Injection, XSS et autres tests applicatifs en boîte noire.
8. **Niveau de maintenance** *(calculé)* : Très actif (56 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-27 (il y a 2 j) ; dernier push toutes branches 2026-11-27 (il y a 2 j). Étoiles : 1 920 ; créé le 2020-06-06.
10. **Licence** *(vérifiée)* : GPL-2.0. Lecture indicative : Copyleft : usage comme outil externe en général possible ; obligations en cas d'embarquement ou de redistribution.
11. **Possibilités d'intégration** *(analyse)* : CLI, sorties JSON/HTML ; sous-processus.
12. **Dépendances** *(analyse)* : Python ; accès réseau vers la cible.
13. **Avantages** *(analyse)* : Léger ; scriptable.
14. **Limites** *(analyse)* : Licence GPL-2.0 ; moins complet que ZAP ; tests actifs.
15. **Intérêt stratégique** *(recommandation)* : Redondance partielle avec ZAP : à évaluer en benchmark avant adoption. **Verdict : Surveiller ou écarter.**

### sqlmap

1. **Nom du projet** : sqlmapproject/sqlmap
2. **URL officielle GitHub** : https://github.com/sqlmapproject/sqlmap
3. **Description** (GitHub, telle quelle) : Automatic SQL injection and database takeover tool
4. **Catégorie** : Sécurité des applications web
5. **Langage** (principal détecté par GitHub) : Python
6. **Architecture technique** *(analyse)* : Outil Python très complet de détection et d'exploitation d'injections SQL (README).
7. **Fonctionnalités principales** *(analyse, README)* : Détection, extraction de données et prise de contrôle de bases : fonction offensive.
8. **Niveau de maintenance** *(calculé)* : Très actif (162 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-24 (il y a 5 j) ; dernier push toutes branches 2026-11-24 (il y a 5 j). Étoiles : 39 078 ; créé le 2012-06-26.
10. **Licence** *(vérifiée)* : GPL-2.0 ou ultérieure avec clarifications : exécuter sqlmap et analyser ses résultats = œuvre dérivée selon l'auteur ; licences alternatives payantes. Lecture indicative : Conditions particulières : lecture attentive du texte et avis juridique avant usage.
11. **Possibilités d'intégration** *(analyse)* : CLI ; sous-processus.
12. **Dépendances** *(analyse)* : Python.
13. **Avantages** *(analyse)* : Référence de la profession.
14. **Limites** *(analyse)* : Licence GPL-2.0 ou ultérieure avec clarifications : l'auteur considère comme œuvre dérivée toute application qui exécute sqlmap et analyse ses résultats, et vend des licences alternatives. Fonction d'exploitation à garder derrière validation humaine.
15. **Intérêt stratégique** *(recommandation)* : À écarter de l'orchestration automatique : l'usage prévu (exécuter et analyser les résultats) tombe dans la définition d'œuvre dérivée de l'auteur ; licence commerciale à négocier ou exclusion. **Verdict : Surveiller ou écarter.**

### ffuf

1. **Nom du projet** : ffuf/ffuf
2. **URL officielle GitHub** : https://github.com/ffuf/ffuf
3. **Description** (GitHub, telle quelle) : Fast web fuzzer written in Go
4. **Catégorie** : Sécurité des applications web
5. **Langage** (principal détecté par GitHub) : Go
6. **Architecture technique** *(analyse)* : Binaire Go de fuzzing web rapide (README).
7. **Fonctionnalités principales** *(analyse, README)* : Découverte de contenu et de paramètres par dictionnaires.
8. **Niveau de maintenance** *(calculé)* : Actif, cadence faible (9 commit(s) en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-09-26 (il y a 64 j) ; dernier push toutes branches 2026-09-26 (il y a 64 j). Étoiles : 17 133 ; créé le 2018-11-08.
10. **Licence** *(vérifiée)* : MIT. Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : CLI JSON ; sous-processus.
12. **Dépendances** *(analyse)* : Go ; listes de mots.
13. **Avantages** *(analyse)* : Rapide ; licence MIT (à confirmer par l'API) ; simple.
14. **Limites** *(analyse)* : Très bruyant ; nécessite limites de débit et listes maîtrisées.
15. **Intérêt stratégique** *(recommandation)* : Brique optionnelle du moteur web, sous quotas stricts. **Verdict : Intégrer (outil externe isolé).**

### wstg

1. **Nom du projet** : OWASP/wstg
2. **URL officielle GitHub** : https://github.com/OWASP/wstg
3. **Description** (GitHub, telle quelle) : The Web Security Testing Guide is a comprehensive Open Source guide to testing the security of web applications and web services.
4. **Catégorie** : Sécurité des applications web
5. **Langage** (principal détecté par GitHub) : CSS
6. **Architecture technique** *(analyse)* : Dépôt de documentation (guide WSTG) ; pas de logiciel exécutable.
7. **Fonctionnalités principales** *(analyse, README)* : Méthodologie complète de test des applications web et services.
8. **Niveau de maintenance** *(calculé)* : Très actif (248 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-27 (il y a 2 j) ; dernier push toutes branches 2026-11-27 (il y a 2 j). Étoiles : 10 498 ; créé le 2017-05-14.
10. **Licence** *(vérifiée)* : CC-BY-SA-4.0. Lecture indicative : Licence de contenu : partage à l'identique si le texte est réutilisé.
11. **Possibilités d'intégration** *(analyse)* : Base de connaissances pour structurer les contrôles et les rapports.
12. **Dépendances** *(analyse)* : Aucune.
13. **Avantages** *(analyse)* : Référence reconnue ; sert de checklist de couverture.
14. **Limites** *(analyse)* : Documentation : n'automatise rien ; licence de contenu CC-BY-SA-4.0 (partage à l'identique si le texte est réutilisé).
15. **Intérêt stratégique** *(recommandation)* : Source du référentiel de contrôles web du plan de test et du reporting. **Verdict : Étudier (référentiel).**

### juice-shop

1. **Nom du projet** : juice-shop/juice-shop
2. **URL officielle GitHub** : https://github.com/juice-shop/juice-shop
3. **Description** (GitHub, telle quelle) : OWASP Juice Shop: Probably the most modern and sophisticated insecure web application
4. **Catégorie** : Sécurité des applications web
5. **Langage** (principal détecté par GitHub) : TypeScript
6. **Architecture technique** *(analyse)* : Application web Node/Angular (README : application insécurisée moderne, utilisable en formation, CTF et comme cobaye pour outils).
7. **Fonctionnalités principales** *(analyse, README)* : Cible de test pour vérifier nos scanners sans risque légal.
8. **Niveau de maintenance** *(calculé)* : Très actif (605 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-28 (il y a 1 j) ; dernier push toutes branches 2026-11-28 (il y a 1 j). Étoiles : 14 577 ; créé le 2014-09-19.
10. **Licence** *(vérifiée)* : MIT. Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : Déploiement en laboratoire isolé.
12. **Dépendances** *(analyse)* : Node.js ou Docker.
13. **Avantages** *(analyse)* : Indispensable à l'assurance qualité sécurité de la plateforme.
14. **Limites** *(analyse)* : Ne représente pas un environnement de production réel.
15. **Intérêt stratégique** *(recommandation)* : Cible de référence du laboratoire de tests automatisés de nos moteurs. **Verdict : Intégrer (cible de test du laboratoire).**


## E. Orchestration, files et automatisation

### celery

1. **Nom du projet** : celery/celery
2. **URL officielle GitHub** : https://github.com/celery/celery
3. **Description** (GitHub, telle quelle) : Distributed Task Queue (development branch)
4. **Catégorie** : Orchestration, files et automatisation
5. **Langage** (principal détecté par GitHub) : Python
6. **Architecture technique** *(analyse)* : Workers Python communiquant par un broker (RabbitMQ ou Redis) ; planification périodique.
7. **Fonctionnalités principales** *(analyse, README)* : Exécution asynchrone, files, tentatives, planification.
8. **Niveau de maintenance** *(calculé)* : Très actif (373 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-29 (il y a 0 j) ; dernier push toutes branches 2026-11-29 (il y a 0 j). Étoiles : 29 286 ; créé le 2009-04-24.
10. **Licence** *(vérifiée)* : BSD-3-Clause (texte). Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : Intégration native avec Python ; tâches pour chaque outil externe.
12. **Dépendances** *(analyse)* : Broker (RabbitMQ ou Redis) et backend de résultats optionnel ; licence BSD-3-Clause.
13. **Avantages** *(analyse)* : Mature ; écosystème large ; adapté à un MVP Python.
14. **Limites** *(analyse)* : Workflows longs, reprise et visibilité limités par rapport à un moteur d'exécution durable ; gestion fine des échecs à construire.
15. **Intérêt stratégique** *(recommandation)* : Option MVP Python ; à remplacer par Temporal si les campagnes deviennent longues et complexes. **Verdict : Intégrer (bibliothèque et workers, option MVP).**

### temporal

1. **Nom du projet** : temporalio/temporal
2. **URL officielle GitHub** : https://github.com/temporalio/temporal
3. **Description** (GitHub, telle quelle) : Temporal service
4. **Catégorie** : Orchestration, files et automatisation
5. **Langage** (principal détecté par GitHub) : Go
6. **Architecture technique** *(analyse)* : Serveur (Go) avec base de persistance ; workflows en code via SDK multi-langages ; README : « durable execution platform ».
7. **Fonctionnalités principales** *(analyse, README)* : Workflows longs, reprise après panne, tentatives, signaux (validation humaine), planification, historique complet.
8. **Niveau de maintenance** *(calculé)* : Très actif (542 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-27 (il y a 2 j) ; dernier push toutes branches 2026-11-29 (il y a 0 j). Étoiles : 24 740 ; créé le 2019-10-16.
10. **Licence** *(vérifiée)* : MIT. Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : SDK Go, Python, TypeScript ; signaux pour les validations humaines.
12. **Dépendances** *(analyse)* : Base de persistance (PostgreSQL/MySQL/Cassandra) ; serveur Temporal.
13. **Avantages** *(analyse)* : Très adapté aux campagnes de scan longues avec points d'approbation et d'arrêt d'urgence ; licence MIT ; très actif.
14. **Limites** *(analyse)* : Courbe d'apprentissage et exploitation d'un cluster ; surdimensionné pour un prototype.
15. **Intérêt stratégique** *(recommandation)* : Choix cible de l'Automation & Orchestration Engine à partir de la phase 2. **Verdict : Adopter.**

### prefect

1. **Nom du projet** : PrefectHQ/prefect
2. **URL officielle GitHub** : https://github.com/PrefectHQ/prefect
3. **Description** (GitHub, telle quelle) : Prefect is a workflow orchestration framework for building resilient data pipelines in Python.
4. **Catégorie** : Orchestration, files et automatisation
5. **Langage** (principal détecté par GitHub) : Python
6. **Architecture technique** *(analyse)* : Framework Python ; flux et tâches décorés ; déploiement local, serveur ou Cloud (README).
7. **Fonctionnalités principales** *(analyse, README)* : Pipelines résilients, planification, observabilité.
8. **Niveau de maintenance** *(calculé)* : Très actif (647 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-27 (il y a 2 j) ; dernier push toutes branches 2026-11-28 (il y a 1 j). Étoiles : 24 258 ; créé le 2018-06-29.
10. **Licence** *(vérifiée)* : Apache-2.0. Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : SDK Python ; API.
12. **Dépendances** *(analyse)* : Python ; base pour le serveur ; agent/worker.
13. **Avantages** *(analyse)* : Simple pour les équipes Python ; licence Apache-2.0 ; actif.
14. **Limites** *(analyse)* : Orienté pipelines de données ; moins naturel que Temporal pour l'attente d'approbations humaines.
15. **Intérêt stratégique** *(recommandation)* : Alternative plus légère à Temporal ; à comparer par un prototype. **Verdict : Surveiller ou écarter.**

### airflow

1. **Nom du projet** : apache/airflow
2. **URL officielle GitHub** : https://github.com/apache/airflow
3. **Description** (GitHub, telle quelle) : Apache Airflow - A platform to programmatically author, schedule, and monitor workflows
4. **Catégorie** : Orchestration, files et automatisation
5. **Langage** (principal détecté par GitHub) : Python
6. **Architecture technique** *(analyse)* : Planificateur, serveur web, workers et base de métadonnées ; workflows définis en Python.
7. **Fonctionnalités principales** *(analyse, README)* : Planification et supervision de pipelines par lots.
8. **Niveau de maintenance** *(calculé)* : Très actif (2 727 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-28 (il y a 1 j) ; dernier push toutes branches 2026-11-29 (il y a 0 j). Étoiles : 47 741 ; créé le 2015-04-13.
10. **Licence** *(vérifiée)* : Apache-2.0. Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : Opérateurs et SDK Python ; API REST.
12. **Dépendances** *(analyse)* : Base de métadonnées, exécuteur (Celery/Kubernetes), broker éventuel.
13. **Avantages** *(analyse)* : Très mature ; licence Apache-2.0 ; supervision riche.
14. **Limites** *(analyse)* : Conçu pour des lots planifiés, pas pour des workflows interactifs longs ; exploitation lourde.
15. **Intérêt stratégique** *(recommandation)* : Peu adapté au cœur de la plateforme ; utile seulement pour des pipelines de données de reporting. **Verdict : Surveiller ou écarter.**

### rabbitmq-server

1. **Nom du projet** : rabbitmq/rabbitmq-server
2. **URL officielle GitHub** : https://github.com/rabbitmq/rabbitmq-server
3. **Description** (GitHub, telle quelle) : Open source RabbitMQ: core server and tier 1 (built-in) plugins
4. **Catégorie** : Orchestration, files et automatisation
5. **Langage** (principal détecté par GitHub) : JavaScript
6. **Architecture technique** *(analyse)* : Serveur Erlang ; AMQP 0-9-1 et 1.0, MQTT, STOMP et streaming (README).
7. **Fonctionnalités principales** *(analyse, README)* : Files, routage, acquittements, haute disponibilité.
8. **Niveau de maintenance** *(calculé)* : Très actif (1 284 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-27 (il y a 2 j) ; dernier push toutes branches 2026-11-28 (il y a 1 j). Étoiles : 13 987 ; créé le 2010-09-20.
10. **Licence** *(vérifiée)* : MPL-2.0 (serveur et plugins de niveau 1) ; certains fichiers OCF en Apache-2.0. Lecture indicative : Copyleft faible (au niveau du fichier ou de la bibliothèque) : à analyser selon l'usage.
11. **Possibilités d'intégration** *(analyse)* : Clients dans tous les langages ; support natif par Celery.
12. **Dépendances** *(analyse)* : Erlang ; stockage disque.
13. **Avantages** *(analyse)* : Fiable ; routage riche ; mature.
14. **Limites** *(analyse)* : Serveur et plugins de niveau 1 sous MPL-2.0, certains fichiers OCF sous Apache-2.0 (texte de licence) ; exploitation d'un cluster à prévoir.
15. **Intérêt stratégique** *(recommandation)* : Broker de référence si Celery est retenu ; inutile avec Temporal. **Verdict : Intégrer (service, si Celery).**

### redis

1. **Nom du projet** : redis/redis
2. **URL officielle GitHub** : https://github.com/redis/redis
3. **Description** (GitHub, telle quelle) : For developers, who are building real-time data-driven applications, Redis is the preferred, fastest, and most feature-rich cache, data structure server, and document and vector query engine.
4. **Catégorie** : Orchestration, files et automatisation
5. **Langage** (principal détecté par GitHub) : C
6. **Architecture technique** *(analyse)* : Serveur C en mémoire avec persistance optionnelle.
7. **Fonctionnalités principales** *(analyse, README)* : Cache, files simples, limitation de débit, verrous distribués.
8. **Niveau de maintenance** *(calculé)* : Très actif (208 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-27 (il y a 2 j) ; dernier push toutes branches 2026-11-28 (il y a 1 j). Étoiles : 77 768 ; créé le 2009-03-21.
10. **Licence** *(vérifiée)* : Redis ≥ 8 : RSALv2, SSPLv1 ou AGPLv3 au choix ; ≤ 7.2 : BSD-3-Clause. Lecture indicative : Conditions particulières : lecture attentive du texte et avis juridique avant usage.
11. **Possibilités d'intégration** *(analyse)* : Clients dans tous les langages.
12. **Dépendances** *(analyse)* : Mémoire ; persistance optionnelle.
13. **Avantages** *(analyse)* : Très répandu ; rapide ; utile pour la limitation de débit et le cache.
14. **Limites** *(analyse)* : Licence : à partir de Redis 8, au choix RSALv2, SSPLv1 ou AGPLv3 ; les versions 7.2 et antérieures restent sous BSD-3 (LICENSE.txt). RSALv2 et SSPL ne sont pas des licences open source standard.
15. **Intérêt stratégique** *(recommandation)* : Utiliser pour cache et limitation de débit uniquement après revue de licence ; Valkey (fork BSD-3-Clause) évite la question. **Verdict : Intégrer (service, après revue de licence).**

### n8n

1. **Nom du projet** : n8n-io/n8n
2. **URL officielle GitHub** : https://github.com/n8n-io/n8n
3. **Description** (GitHub, telle quelle) : Fair-code workflow automation platform with native AI capabilities. Combine visual building with custom code, self-host or cloud, 400+ integrations.
4. **Catégorie** : Orchestration, files et automatisation
5. **Langage** (principal détecté par GitHub) : TypeScript
6. **Architecture technique** *(analyse)* : Plateforme Node.js avec éditeur visuel et plus de 1500 intégrations (README) ; modèle « fair-code ».
7. **Fonctionnalités principales** *(analyse, README)* : Automatisation de tâches inter-outils, notifications, glue.
8. **Niveau de maintenance** *(calculé)* : Très actif (4 716 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-29 (il y a 0 j) ; dernier push toutes branches 2026-11-29 (il y a 0 j). Étoiles : 212 449 ; créé le 2019-06-22.
10. **Licence** *(vérifiée)* : Sustainable Use License 1.0 : usage interne ou non commercial ; fichiers « .ee. » sous licence entreprise. Lecture indicative : Conditions particulières : lecture attentive du texte et avis juridique avant usage.
11. **Possibilités d'intégration** *(analyse)* : Webhooks, API.
12. **Dépendances** *(analyse)* : Node.js, base de données.
13. **Avantages** *(analyse)* : Rapide pour prototyper des automatisations et notifications.
14. **Limites** *(analyse)* : Sustainable Use License : usage pour ses propres besoins internes ou non commercial ; distribution uniquement gratuite et non commerciale ; fichiers « .ee. » sous licence entreprise (LICENSE.md). Incompatible avec un produit commercialisé.
15. **Intérêt stratégique** *(recommandation)* : À réserver aux automatisations internes ; à exclure comme composant du produit commercialisé. **Verdict : Surveiller ou écarter.**


## F. Frameworks offensifs et référentiels d'attaque (usage autorisé uniquement)

### metasploit-framework

1. **Nom du projet** : rapid7/metasploit-framework
2. **URL officielle GitHub** : https://github.com/rapid7/metasploit-framework
3. **Description** (GitHub, telle quelle) : Metasploit Framework
4. **Catégorie** : Frameworks offensifs et référentiels d'attaque (usage autorisé uniquement)
5. **Langage** (principal détecté par GitHub) : Ruby
6. **Architecture technique** *(analyse)* : Framework Ruby modulaire (exploits, charges, auxiliaires) ; licence de type BSD (README).
7. **Fonctionnalités principales** *(analyse, README)* : Exploitation, modules auxiliaires, post-exploitation.
8. **Niveau de maintenance** *(calculé)* : Très actif (926 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-27 (il y a 2 j) ; dernier push toutes branches 2026-11-27 (il y a 2 j). Étoiles : 39 707 ; créé le 2011-08-30.
10. **Licence** *(vérifiée)* : BSD-3-Clause (fichier COPYRIGHT). Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : Console, API RPC ; usage sous contrôle.
12. **Dépendances** *(analyse)* : Ruby, base de données ; nombreuses dépendances.
13. **Avantages** *(analyse)* : Référence mondiale ; très actif ; licence BSD-3-Clause (fichier COPYRIGHT).
14. **Limites** *(analyse)* : Fonction offensive : intégration uniquement derrière autorisation écrite, périmètre, validation humaine et journalisation ; Metasploit Pro est un produit distinct (non étudié).
15. **Intérêt stratégique** *(recommandation)* : Connecteur optionnel désactivé par défaut ; ne pas exécuter automatiquement. **Verdict : Surveiller ou écarter.**

### sliver

1. **Nom du projet** : BishopFox/sliver
2. **URL officielle GitHub** : https://github.com/BishopFox/sliver
3. **Description** (GitHub, telle quelle) : Adversary Emulation Framework
4. **Catégorie** : Frameworks offensifs et référentiels d'attaque (usage autorisé uniquement)
5. **Langage** (principal détecté par GitHub) : Go
6. **Architecture technique** *(analyse)* : Serveur et implants Go ; C2 via mTLS, WireGuard, HTTP(S) et DNS ; implants compilés dynamiquement (README).
7. **Fonctionnalités principales** *(analyse, README)* : Émulation d'adversaire pour tests autorisés.
8. **Niveau de maintenance** *(calculé)* : Très actif (148 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-25 (il y a 4 j) ; dernier push toutes branches 2026-11-25 (il y a 4 j). Étoiles : 12 457 ; créé le 2019-01-17.
10. **Licence** *(vérifiée)* : GPL-3.0. Lecture indicative : Copyleft : usage comme outil externe en général possible ; obligations en cas d'embarquement ou de redistribution.
11. **Possibilités d'intégration** *(analyse)* : Client console et API gRPC.
12. **Dépendances** *(analyse)* : Go.
13. **Avantages** *(analyse)* : Utile pour des exercices de red team autorisés.
14. **Limites** *(analyse)* : Licence GPL-3.0 ; C2 : sensibilité élevée ; hors périmètre d'un MVP.
15. **Intérêt stratégique** *(recommandation)* : Hors cœur de plateforme ; à étudier seulement pour de futurs exercices purple team encadrés. **Verdict : Surveiller ou écarter.**

### caldera

1. **Nom du projet** : apache/caldera
2. **URL officielle GitHub** : https://github.com/apache/caldera
3. **Description** (GitHub, telle quelle) : Automated Adversary Emulation Platform
4. **Catégorie** : Frameworks offensifs et référentiels d'attaque (usage autorisé uniquement)
5. **Langage** (principal détecté par GitHub) : Python
6. **Architecture technique** *(analyse)* : Système cœur plus plugins ; construit sur MITRE ATT&CK ; projet de recherche actif du MITRE (README) ; dépôt désormais sous apache/caldera.
7. **Fonctionnalités principales** *(analyse, README)* : Automatise l'émulation d'adversaire, assiste les red teams et automatise la réponse à incident.
8. **Niveau de maintenance** *(calculé)* : Actif, cadence faible (5 commit(s) en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-19 (il y a 10 j) ; dernier push toutes branches 2026-11-23 (il y a 6 j). Étoiles : 7 579 ; créé le 2017-11-29.
10. **Licence** *(vérifiée)* : Apache-2.0. Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : API REST, plugins.
12. **Dépendances** *(analyse)* : Python ; agents sur les cibles.
13. **Avantages** *(analyse)* : Licence Apache-2.0 ; alignée ATT&CK ; automatisation d'opérations.
14. **Limites** *(analyse)* : Déploie des agents sur des machines : à restreindre aux laboratoires et exercices autorisés.
15. **Intérêt stratégique** *(recommandation)* : Candidat pour un module de validation de détections (purple team), en phase 4. **Verdict : Étudier (inspiration).**

### atomic-red-team

1. **Nom du projet** : redcanaryco/atomic-red-team
2. **URL officielle GitHub** : https://github.com/redcanaryco/atomic-red-team
3. **Description** (GitHub, telle quelle) : Small and highly portable detection tests based on MITRE's ATT&CK.
4. **Catégorie** : Frameworks offensifs et référentiels d'attaque (usage autorisé uniquement)
5. **Langage** (principal détecté par GitHub) : C
6. **Architecture technique** *(analyse)* : Dépôt de tests atomiques (YAML) mappés à ATT&CK, exécutables en ligne de commande (README).
7. **Fonctionnalités principales** *(analyse, README)* : Tests portables et reproductibles pour valider des détections.
8. **Niveau de maintenance** *(calculé)* : Très actif (61 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-06 (il y a 23 j) ; dernier push toutes branches 2026-11-23 (il y a 6 j). Étoiles : 12 940 ; créé le 2017-10-11.
10. **Licence** *(vérifiée)* : MIT. Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : Exécution sous contrôle sur des hôtes de test.
12. **Dépendances** *(analyse)* : PowerShell/Invoke-AtomicRedTeam selon la plateforme.
13. **Avantages** *(analyse)* : Licence MIT ; mappage ATT&CK ; reproductible.
14. **Limites** *(analyse)* : Exécute des comportements d'attaque réels sur l'hôte : uniquement en laboratoire et sur périmètre approuvé.
15. **Intérêt stratégique** *(recommandation)* : Option pour un module de validation de contrôles, plus tard. **Verdict : Étudier (inspiration).**

### attack-stix-data

1. **Nom du projet** : mitre-attack/attack-stix-data
2. **URL officielle GitHub** : https://github.com/mitre-attack/attack-stix-data
3. **Description** (GitHub, telle quelle) : STIX data representing MITRE ATT&CK
4. **Catégorie** : Frameworks offensifs et référentiels d'attaque (usage autorisé uniquement)
5. **Langage** (principal détecté par GitHub) : -
6. **Architecture technique** *(analyse)* : Dépôt de données STIX 2 de la base ATT&CK (README).
7. **Fonctionnalités principales** *(analyse, README)* : Tactiques, techniques et groupes pour l'enrichissement.
8. **Niveau de maintenance** *(calculé)* : Actif, cadence faible (6 commit(s) en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-05 (il y a 24 j) ; dernier push toutes branches 2026-11-05 (il y a 24 j). Étoiles : 737 ; créé le 2021-05-20.
10. **Licence** *(vérifiée)* : Licence MITRE : usage recherche, développement et commercial autorisé avec copyright et licence reproduits. Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : Import dans le référentiel de l'outil.
12. **Dépendances** *(analyse)* : Aucune (données).
13. **Avantages** *(analyse)* : Source officielle MITRE ; structurée.
14. **Limites** *(analyse)* : La licence MITRE autorise l'usage recherche, développement et commercial à condition de reproduire le copyright et la licence ; volume de données.
15. **Intérêt stratégique** *(recommandation)* : Référentiel ATT&CK du moteur de corrélation et du reporting. **Verdict : Adopter (données).**


## G. Intelligence artificielle et security intelligence

### langchain

1. **Nom du projet** : langchain-ai/langchain
2. **URL officielle GitHub** : https://github.com/langchain-ai/langchain
3. **Description** (GitHub, telle quelle) : The agent engineering platform.
4. **Catégorie** : Intelligence artificielle et security intelligence
5. **Langage** (principal détecté par GitHub) : Python
6. **Architecture technique** *(analyse)* : Bibliothèque Python/TypeScript d'abstractions (modèles, outils, chaînes, récupérateurs).
7. **Fonctionnalités principales** *(analyse, README)* : Connecteurs de modèles et d'outils, composition d'appels LLM.
8. **Niveau de maintenance** *(calculé)* : Très actif (607 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-28 (il y a 1 j) ; dernier push toutes branches 2026-11-29 (il y a 0 j). Étoiles : 150 139 ; créé le 2022-10-17.
10. **Licence** *(vérifiée)* : MIT. Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : Intégrations nombreuses (modèles, bases vectorielles).
12. **Dépendances** *(analyse)* : Python ; SDK des fournisseurs.
13. **Avantages** *(analyse)* : Large écosystème ; activité très élevée.
14. **Limites** *(analyse)* : Abstractions épaisses et changements d'API fréquents ; surcouche pas toujours nécessaire quand on appelle directement un SDK de fournisseur.
15. **Intérêt stratégique** *(recommandation)* : À utiliser avec parcimonie ; préférer les SDK officiels et une couche d'orchestration minimale. **Verdict : Surveiller ou écarter.**

### langgraph

1. **Nom du projet** : langchain-ai/langgraph
2. **URL officielle GitHub** : https://github.com/langchain-ai/langgraph
3. **Description** (GitHub, telle quelle) : Build resilient agents.
4. **Catégorie** : Intelligence artificielle et security intelligence
5. **Langage** (principal détecté par GitHub) : Python
6. **Architecture technique** *(analyse)* : Framework bas niveau pour agents durables et à état, graphes de nœuds et reprise (README).
7. **Fonctionnalités principales** *(analyse, README)* : Agents multi-étapes avec persistance, points d'interruption et validation humaine.
8. **Niveau de maintenance** *(calculé)* : Très actif (280 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-25 (il y a 4 j) ; dernier push toutes branches 2026-11-29 (il y a 0 j). Étoiles : 45 568 ; créé le 2023-08-09.
10. **Licence** *(vérifiée)* : MIT. Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : S'intègre à n'importe quel fournisseur LLM ; points d'arrêt humain.
12. **Dépendances** *(analyse)* : Python/JS ; SDK de modèles ; persistance (base).
13. **Avantages** *(analyse)* : Adapté à notre exigence de validation humaine et de traçabilité ; licence MIT (à confirmer par l'API).
14. **Limites** *(analyse)* : Couplage à l'écosystème LangChain ; une partie des fonctions de supervision est commerciale (LangSmith).
15. **Intérêt stratégique** *(recommandation)* : Candidat pour l'AI Intelligence Engine ; comparer avec Temporal pour la durabilité des flux. **Verdict : Intégrer (outil externe isolé).**

### llama_index

1. **Nom du projet** : run-llama/llama_index
2. **URL officielle GitHub** : https://github.com/run-llama/llama_index
3. **Description** (GitHub, telle quelle) : LlamaIndex is the document processing platform for AI
4. **Catégorie** : Intelligence artificielle et security intelligence
5. **Langage** (principal détecté par GitHub) : Python
6. **Architecture technique** *(analyse)* : Bibliothèque Python de connecteurs de données, index et requêtes ; README : l'accent actuel est l'analyse et l'extraction de documents (offre LlamaCloud).
7. **Fonctionnalités principales** *(analyse, README)* : Ingestion de documents, indexation, interrogation.
8. **Niveau de maintenance** *(calculé)* : Très actif (67 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-26 (il y a 3 j) ; dernier push toutes branches 2026-11-26 (il y a 3 j). Étoiles : 53 064 ; créé le 2022-11-02.
10. **Licence** *(vérifiée)* : MIT. Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : Nombreux connecteurs.
12. **Dépendances** *(analyse)* : Python ; base vectorielle ; fournisseur LLM.
13. **Avantages** *(analyse)* : Très utilisé pour le RAG ; licence MIT (à confirmer).
14. **Limites** *(analyse)* : Orientation produit vers l'extraction de documents ; surcouche parfois inutile.
15. **Intérêt stratégique** *(recommandation)* : À étudier pour le RAG sur la base de connaissances ; un RAG léger maison peut suffire. **Verdict : Surveiller ou écarter.**

### ollama

1. **Nom du projet** : ollama/ollama
2. **URL officielle GitHub** : https://github.com/ollama/ollama
3. **Description** (GitHub, telle quelle) : Get up and running with Inkling, Kimi, GLM, MiniMax, DeepSeek, gpt-oss, Qwen, Gemma and other models.
4. **Catégorie** : Intelligence artificielle et security intelligence
5. **Langage** (principal détecté par GitHub) : Go
6. **Architecture technique** *(analyse)* : Serveur local avec API HTTP et catalogue de modèles (README).
7. **Fonctionnalités principales** *(analyse, README)* : Modèles hébergés en local ou en cloud, confidentialité des données.
8. **Niveau de maintenance** *(calculé)* : Très actif (324 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-28 (il y a 1 j) ; dernier push toutes branches 2026-11-29 (il y a 0 j). Étoiles : 188 493 ; créé le 2023-06-26.
10. **Licence** *(vérifiée)* : MIT. Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : API HTTP compatible ; Docker officiel.
12. **Dépendances** *(analyse)* : Matériel (GPU recommandé) ; téléchargement de modèles.
13. **Avantages** *(analyse)* : Simple ; données restant en interne ; idéal pour environnements isolés.
14. **Limites** *(analyse)* : Qualité des modèles locaux inférieure aux modèles de pointe ; capacité matérielle à dimensionner ; licences des modèles distinctes.
15. **Intérêt stratégique** *(recommandation)* : Option pour les clients exigeant zéro sortie de données ; second plan derrière les API de pointe. **Verdict : Intégrer (service local optionnel).**

### vllm

1. **Nom du projet** : vllm-project/vllm
2. **URL officielle GitHub** : https://github.com/vllm-project/vllm
3. **Description** (GitHub, telle quelle) : A high-throughput and memory-efficient inference and serving engine for LLMs
4. **Catégorie** : Intelligence artificielle et security intelligence
5. **Langage** (principal détecté par GitHub) : Python
6. **Architecture technique** *(analyse)* : Moteur d'inférence Python/CUDA avec API compatible OpenAI (README : serving rapide et économique).
7. **Fonctionnalités principales** *(analyse, README)* : Déploiement de modèles ouverts à grande échelle.
8. **Niveau de maintenance** *(calculé)* : Très actif (5 835 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-29 (il y a 0 j) ; dernier push toutes branches 2026-11-29 (il y a 0 j). Étoiles : 97 816 ; créé le 2023-02-09.
10. **Licence** *(vérifiée)* : Apache-2.0. Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : API compatible OpenAI ; Kubernetes.
12. **Dépendances** *(analyse)* : GPU ; Python.
13. **Avantages** *(analyse)* : Performances élevées ; licence Apache-2.0 (à confirmer).
14. **Limites** *(analyse)* : Exploitation exigeante (GPU, mémoire) ; utile seulement à grande échelle auto-hébergée.
15. **Intérêt stratégique** *(recommandation)* : Phase 4 uniquement, si un hébergement privé de modèles devient nécessaire. **Verdict : Surveiller ou écarter.**

### anthropic-sdk-python

1. **Nom du projet** : anthropics/anthropic-sdk-python
2. **URL officielle GitHub** : https://github.com/anthropics/anthropic-sdk-python
3. **Description** (GitHub, telle quelle) : (aucune)
4. **Catégorie** : Intelligence artificielle et security intelligence
5. **Langage** (principal détecté par GitHub) : Python
6. **Architecture technique** *(analyse)* : Bibliothèque cliente officielle de l'API.
7. **Fonctionnalités principales** *(analyse, README)* : Appels aux modèles Claude, streaming, outils.
8. **Niveau de maintenance** *(calculé)* : Très actif (599 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-24 (il y a 5 j) ; dernier push toutes branches 2026-11-24 (il y a 5 j). Étoiles : 4 121 ; créé le 2023-01-17.
10. **Licence** *(vérifiée)* : Apache-2.0. Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : Direct depuis nos services Python.
12. **Dépendances** *(analyse)* : Python ; clé d'API (service commercial).
13. **Avantages** *(analyse)* : Officiel ; typé ; maintenu par le fournisseur.
14. **Limites** *(analyse)* : Dépendance à un fournisseur commercial : conditions d'utilisation, rétention des données et coûts à valider contractuellement.
15. **Intérêt stratégique** *(recommandation)* : Connecteur principal possible de l'analyste IA, derrière une passerelle interchangeable. **Verdict : Intégrer (bibliothèque).**

### openai-python

1. **Nom du projet** : openai/openai-python
2. **URL officielle GitHub** : https://github.com/openai/openai-python
3. **Description** (GitHub, telle quelle) : The official Python library for the OpenAI API
4. **Catégorie** : Intelligence artificielle et security intelligence
5. **Langage** (principal détecté par GitHub) : Python
6. **Architecture technique** *(analyse)* : Bibliothèque cliente officielle de l'API.
7. **Fonctionnalités principales** *(analyse, README)* : Appels aux modèles OpenAI, streaming, outils.
8. **Niveau de maintenance** *(calculé)* : Très actif (413 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-26 (il y a 3 j) ; dernier push toutes branches 2026-11-29 (il y a 0 j). Étoiles : 32 281 ; créé le 2020-10-25.
10. **Licence** *(vérifiée)* : Apache-2.0. Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : Direct depuis nos services Python ; format repris par de nombreux serveurs compatibles.
12. **Dépendances** *(analyse)* : Python ; clé d'API (service commercial).
13. **Avantages** *(analyse)* : Officiel ; format d'API devenu standard de fait.
14. **Limites** *(analyse)* : Dépendance fournisseur ; conditions d'utilisation et rétention à valider.
15. **Intérêt stratégique** *(recommandation)* : Second connecteur, via la passerelle de modèles. **Verdict : Intégrer (bibliothèque).**

### python-genai

1. **Nom du projet** : googleapis/python-genai
2. **URL officielle GitHub** : https://github.com/googleapis/python-genai
3. **Description** (GitHub, telle quelle) : Google Gen AI Python SDK provides an interface for developers to integrate Google's generative models into their Python applications.
4. **Catégorie** : Intelligence artificielle et security intelligence
5. **Langage** (principal détecté par GitHub) : Python
6. **Architecture technique** *(analyse)* : Bibliothèque cliente officielle Google (Gemini).
7. **Fonctionnalités principales** *(analyse, README)* : Appels aux modèles Gemini.
8. **Niveau de maintenance** *(calculé)* : Très actif (255 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-24 (il y a 5 j) ; dernier push toutes branches 2026-11-27 (il y a 2 j). Étoiles : 4 096 ; créé le 2024-12-06.
10. **Licence** *(vérifiée)* : Apache-2.0. Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : Direct depuis nos services Python.
12. **Dépendances** *(analyse)* : Python ; clé d'API ou compte cloud.
13. **Avantages** *(analyse)* : Officiel ; maintenu par Google.
14. **Limites** *(analyse)* : Dépendance fournisseur ; options de rétention et de localisation des données à valider.
15. **Intérêt stratégique** *(recommandation)* : Troisième connecteur possible ; utile pour la comparaison de qualité. **Verdict : Intégrer (bibliothèque).**

### litellm

1. **Nom du projet** : BerriAI/litellm
2. **URL officielle GitHub** : https://github.com/BerriAI/litellm
3. **Description** (GitHub, telle quelle) : The fastest, litest AI Gateway. Rust core with Python SDK. Call 100+ LLM APIs in OpenAI (or native) format with cost tracking, guardrails, load balancing, and logging [Bedrock, Azure, OpenAI, Anthropic, OpenAI, VertexAI, vLLM, Nvidia NIM]
4. **Catégorie** : Intelligence artificielle et security intelligence
5. **Langage** (principal détecté par GitHub) : Python
6. **Architecture technique** *(analyse)* : Bibliothèque et serveur proxy exposant le format OpenAI vers de nombreux fournisseurs (README) ; offre entreprise séparée.
7. **Fonctionnalités principales** *(analyse, README)* : Routage entre modèles, clés, budgets, journalisation.
8. **Niveau de maintenance** *(calculé)* : Très actif (11 859 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-29 (il y a 0 j) ; dernier push toutes branches 2026-11-29 (il y a 0 j). Étoiles : 64 114 ; créé le 2023-07-27.
10. **Licence** *(vérifiée)* : MIT, sauf le répertoire litellm/enterprise (licence entreprise). Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : API compatible OpenAI ; remplace les appels directs.
12. **Dépendances** *(analyse)* : Python ; base de données pour le proxy.
13. **Avantages** *(analyse)* : Évite le verrouillage fournisseur ; suivi de coûts ; actif.
14. **Limites** *(analyse)* : MIT hors du répertoire litellm/enterprise (licence entreprise) ; couche supplémentaire à sécuriser et à exploiter.
15. **Intérêt stratégique** *(recommandation)* : Candidat pour la passerelle de modèles de l'AI Engine (substituable par une couche maison). **Verdict : Étudier (inspiration).**

### qdrant

1. **Nom du projet** : qdrant/qdrant
2. **URL officielle GitHub** : https://github.com/qdrant/qdrant
3. **Description** (GitHub, telle quelle) : Qdrant - High-performance, massive-scale Vector Database and Vector Search Engine for the next generation of AI. Also available in the cloud https://cloud.qdrant.io/
4. **Catégorie** : Intelligence artificielle et security intelligence
5. **Langage** (principal détecté par GitHub) : Rust
6. **Architecture technique** *(analyse)* : Serveur de recherche de similarité vectorielle avec API (README).
7. **Fonctionnalités principales** *(analyse, README)* : Stockage et recherche de vecteurs avec filtres.
8. **Niveau de maintenance** *(calculé)* : Très actif (746 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-16 (il y a 13 j) ; dernier push toutes branches 2026-11-29 (il y a 0 j). Étoiles : 35 760 ; créé le 2020-05-30.
10. **Licence** *(vérifiée)* : Apache-2.0. Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : API REST/gRPC et clients.
12. **Dépendances** *(analyse)* : Rust ; stockage disque.
13. **Avantages** *(analyse)* : Licence Apache-2.0 ; performante.
14. **Limites** *(analyse)* : Service supplémentaire à exploiter ; pgvector peut suffire à petite échelle.
15. **Intérêt stratégique** *(recommandation)* : À considérer en phase 3 si la recherche vectorielle dépasse ce que PostgreSQL supporte. **Verdict : Étudier (inspiration).**

### pgvector

1. **Nom du projet** : pgvector/pgvector
2. **URL officielle GitHub** : https://github.com/pgvector/pgvector
3. **Description** (GitHub, telle quelle) : Open-source vector similarity search for Postgres
4. **Catégorie** : Intelligence artificielle et security intelligence
5. **Langage** (principal détecté par GitHub) : C
6. **Architecture technique** *(analyse)* : Extension PostgreSQL ; recherche exacte et approchée, plusieurs types de vecteurs et distances (README).
7. **Fonctionnalités principales** *(analyse, README)* : Stockage des vecteurs avec le reste des données.
8. **Niveau de maintenance** *(calculé)* : Très actif (140 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-28 (il y a 1 j) ; dernier push toutes branches 2026-11-29 (il y a 0 j). Étoiles : 23 860 ; créé le 2021-04-20.
10. **Licence** *(vérifiée)* : PostgreSQL License (texte). Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : SQL standard ; aucune brique supplémentaire.
12. **Dépendances** *(analyse)* : PostgreSQL.
13. **Avantages** *(analyse)* : Réduit le nombre de services ; transactions communes avec les données métier ; PostgreSQL License.
14. **Limites** *(analyse)* : Moins de fonctions et de passage à l'échelle qu'une base dédiée.
15. **Intérêt stratégique** *(recommandation)* : Choix par défaut pour le RAG de la plateforme (une seule base à opérer). **Verdict : Adopter.**

### PentestGPT

1. **Nom du projet** : GreyDGL/PentestGPT
2. **URL officielle GitHub** : https://github.com/GreyDGL/PentestGPT
3. **Description** (GitHub, telle quelle) : Automated Penetration Testing Agentic Framework Powered by Large Language Models
4. **Catégorie** : Intelligence artificielle et security intelligence
5. **Langage** (principal détecté par GitHub) : Python
6. **Architecture technique** *(analyse)* : Framework Python d'agent piloté par LLM pour le pentest ; README : framework agentique de test d'intrusion automatisé.
7. **Fonctionnalités principales** *(analyse, README)* : Assistance au raisonnement d'un test d'intrusion par LLM.
8. **Niveau de maintenance** *(calculé)* : Faible : aucun commit en 90 j, dernier il y a 138 j
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-07-14 (il y a 138 j) ; dernier push toutes branches 2026-07-14 (il y a 138 j). Étoiles : 16 670 ; créé le 2023-02-27.
10. **Licence** *(vérifiée)* : MIT. Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : CLI ; non conçu comme composant embarqué.
12. **Dépendances** *(analyse)* : Python ; clés d'API d'un fournisseur LLM.
13. **Avantages** *(analyse)* : Licence MIT ; point de départ de recherche reconnu.
14. **Limites** *(analyse)* : Dernier commit il y a plus de quatre mois dans nos relevés ; un agent qui enchaîne des actions offensives est à haut risque ; les sorties d'un LLM ne sont pas des preuves.
15. **Intérêt stratégique** *(recommandation)* : À étudier pour les patterns de planification ; ne pas intégrer d'exécution autonome. **Verdict : Étudier (inspiration).**


## H. Bases de données et data intelligence

### postgres

1. **Nom du projet** : postgres/postgres
2. **URL officielle GitHub** : https://github.com/postgres/postgres
3. **Description** (GitHub, telle quelle) : Mirror of the official PostgreSQL GIT repository. Note that this is just a *mirror* - we don't work with pull requests on github. To contribute, please see https://wiki.postgresql.org/wiki/Submitting_a_Patch
4. **Catégorie** : Bases de données et data intelligence
5. **Langage** (principal détecté par GitHub) : C
6. **Architecture technique** *(analyse)* : SGBD relationnel avec extensions (JSONB, pgvector, partitionnement) ; dépôt miroir du code source.
7. **Fonctionnalités principales** *(analyse, README)* : Stockage transactionnel des actifs, résultats, utilisateurs, projets, historiques.
8. **Niveau de maintenance** *(calculé)* : Très actif (938 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-29 (il y a 0 j) ; dernier push toutes branches 2026-11-29 (il y a 0 j). Étoiles : 22 994 ; créé le 2010-09-21.
10. **Licence** *(vérifiée)* : PostgreSQL License (fichier COPYRIGHT). Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : SQL, extensions, très large écosystème d'outils.
12. **Dépendances** *(analyse)* : Serveur dédié ou service géré.
13. **Avantages** *(analyse)* : PostgreSQL License permissive (fichier COPYRIGHT) ; fiabilité ; un seul moteur pour relationnel, JSON, vecteurs et files.
14. **Limites** *(analyse)* : Moins adapté à la recherche plein texte à très grande échelle ; le dépôt GitHub est un miroir.
15. **Intérêt stratégique** *(recommandation)* : Base de référence de la plateforme (système de vérité). **Verdict : Adopter.**

### mongo

1. **Nom du projet** : mongodb/mongo
2. **URL officielle GitHub** : https://github.com/mongodb/mongo
3. **Description** (GitHub, telle quelle) : The MongoDB Database
4. **Catégorie** : Bases de données et data intelligence
5. **Langage** (principal détecté par GitHub) : C++
6. **Architecture technique** *(analyse)* : Serveur de base de données documentaire (mongod, mongos) (README).
7. **Fonctionnalités principales** *(analyse, README)* : Stockage de documents JSON flexibles.
8. **Niveau de maintenance** *(calculé)* : Très actif (2 182 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-27 (il y a 2 j) ; dernier push toutes branches 2026-11-27 (il y a 2 j). Étoiles : 28 751 ; créé le 2009-01-15.
10. **Licence** *(vérifiée)* : SSPL v1 (LICENSE-Community.txt), non reconnue comme open source par l'OSI. Lecture indicative : Conditions particulières : lecture attentive du texte et avis juridique avant usage.
11. **Possibilités d'intégration** *(analyse)* : Pilotes pour tous les langages.
12. **Dépendances** *(analyse)* : Serveur ; réplication/sharding.
13. **Avantages** *(analyse)* : Modèle flexible pour des sorties d'outils hétérogènes.
14. **Limites** *(analyse)* : Serveur sous SSPL v1 (LICENSE-Community.txt), licence que l'OSI ne reconnaît pas comme open source : risque pour une offre de service ; PostgreSQL/JSONB couvre le besoin.
15. **Intérêt stratégique** *(recommandation)* : À écarter : PostgreSQL avec JSONB couvre le besoin sans risque de licence. **Verdict : Surveiller ou écarter.**

### elasticsearch

1. **Nom du projet** : elastic/elasticsearch
2. **URL officielle GitHub** : https://github.com/elastic/elasticsearch
3. **Description** (GitHub, telle quelle) : Free and Open Source, Distributed, RESTful Search Engine
4. **Catégorie** : Bases de données et data intelligence
5. **Langage** (principal détecté par GitHub) : Java
6. **Architecture technique** *(analyse)* : Moteur distribué de recherche et d'agrégation.
7. **Fonctionnalités principales** *(analyse, README)* : Recherche plein texte et analytique de journaux et résultats.
8. **Niveau de maintenance** *(calculé)* : Très actif (4 325 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-29 (il y a 0 j) ; dernier push toutes branches 2026-11-29 (il y a 0 j). Étoiles : 78 822 ; créé le 2010-02-08.
10. **Licence** *(vérifiée)* : Triple licence : AGPL-3.0 seule, SSPL v1 ou Elastic License 2.0 (certaines parties Apache-2.0). Lecture indicative : Conditions particulières : lecture attentive du texte et avis juridique avant usage.
11. **Possibilités d'intégration** *(analyse)* : API REST.
12. **Dépendances** *(analyse)* : Cluster dédié ; mémoire importante.
13. **Avantages** *(analyse)* : Très performant pour la recherche ; écosystème riche.
14. **Limites** *(analyse)* : Triple licence : AGPL-3.0 seule, SSPL v1 ou Elastic License 2.0 (certaines parties en Apache 2.0) ; coût d'exploitation.
15. **Intérêt stratégique** *(recommandation)* : À comparer à OpenSearch ; probablement inutile avant la phase 3. **Verdict : Surveiller ou écarter.**

### OpenSearch

1. **Nom du projet** : opensearch-project/OpenSearch
2. **URL officielle GitHub** : https://github.com/opensearch-project/OpenSearch
3. **Description** (GitHub, telle quelle) : 🔎 Open source distributed and RESTful search engine.
4. **Catégorie** : Bases de données et data intelligence
5. **Langage** (principal détecté par GitHub) : Java
6. **Architecture technique** *(analyse)* : Moteur distribué issu d'un fork d'Elasticsearch, gouvernance ouverte (README).
7. **Fonctionnalités principales** *(analyse, README)* : Recherche plein texte, agrégations, tableaux de bord.
8. **Niveau de maintenance** *(calculé)* : Très actif (323 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-27 (il y a 2 j) ; dernier push toutes branches 2026-11-28 (il y a 1 j). Étoiles : 14 087 ; créé le 2021-01-29.
10. **Licence** *(vérifiée)* : Apache-2.0. Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : API REST ; clients ; compatible avec de nombreux outils.
12. **Dépendances** *(analyse)* : Cluster dédié ; mémoire importante.
13. **Avantages** *(analyse)* : Licence Apache-2.0 ; adapté à l'indexation des résultats et journaux d'audit.
14. **Limites** *(analyse)* : Exploitation lourde ; redondant avec PostgreSQL au début.
15. **Intérêt stratégique** *(recommandation)* : Ajouter en phase 3 pour la recherche transversale et l'audit volumineux. **Verdict : Intégrer (service, phase 3).**


## I. Infrastructure et DevSecOps

### moby

1. **Nom du projet** : moby/moby
2. **URL officielle GitHub** : https://github.com/moby/moby
3. **Description** (GitHub, telle quelle) : The Moby Project - a collaborative project for the container ecosystem to assemble container-based systems
4. **Catégorie** : Infrastructure et DevSecOps
5. **Langage** (principal détecté par GitHub) : Go
6. **Architecture technique** *(analyse)* : Projet amont de Docker Engine ; gestion d'images et de conteneurs.
7. **Fonctionnalités principales** *(analyse, README)* : Empaquetage et exécution de conteneurs.
8. **Niveau de maintenance** *(calculé)* : Très actif (1 212 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-27 (il y a 2 j) ; dernier push toutes branches 2026-11-28 (il y a 1 j). Étoiles : 72 330 ; créé le 2013-01-18.
10. **Licence** *(vérifiée)* : Apache-2.0. Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : API Docker ; Compose ; CI.
12. **Dépendances** *(analyse)* : Noyau Linux.
13. **Avantages** *(analyse)* : Standard de fait ; reproductibilité.
14. **Limites** *(analyse)* : Isolation de conteneur insuffisante à elle seule pour des outils offensifs : ajouter gVisor ou Firecracker.
15. **Intérêt stratégique** *(recommandation)* : Base du déploiement et de l'exécution des outils, avec isolation renforcée. **Verdict : Adopter.**

### kubernetes

1. **Nom du projet** : kubernetes/kubernetes
2. **URL officielle GitHub** : https://github.com/kubernetes/kubernetes
3. **Description** (GitHub, telle quelle) : Production-Grade Container Scheduling and Management
4. **Catégorie** : Infrastructure et DevSecOps
5. **Langage** (principal détecté par GitHub) : Go
6. **Architecture technique** *(analyse)* : Plan de contrôle et nœuds de calcul pour conteneurs.
7. **Fonctionnalités principales** *(analyse, README)* : Déploiement, mise à l'échelle, politiques réseau.
8. **Niveau de maintenance** *(calculé)* : Très actif (3 295 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-27 (il y a 2 j) ; dernier push toutes branches 2026-11-27 (il y a 2 j). Étoiles : 129 355 ; créé le 2014-06-06.
10. **Licence** *(vérifiée)* : Apache-2.0. Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : Opérateurs, Helm, politiques.
12. **Dépendances** *(analyse)* : Cluster ; compétences d'exploitation.
13. **Avantages** *(analyse)* : Mise à l'échelle et isolation des charges ; NetworkPolicy pour restreindre les sorties des outils.
14. **Limites** *(analyse)* : Complexité d'exploitation élevée ; inutile pour un MVP.
15. **Intérêt stratégique** *(recommandation)* : Phase 2 ou 3, quand les charges de scan le justifient. **Verdict : Intégrer (exploitation, phase 2 ou 3).**

### terraform

1. **Nom du projet** : hashicorp/terraform
2. **URL officielle GitHub** : https://github.com/hashicorp/terraform
3. **Description** (GitHub, telle quelle) : Terraform enables you to safely and predictably create, change, and improve infrastructure. It is a source-available tool that codifies APIs into declarative configuration files that can be shared amongst team members, treated as code, edited, reviewed, and versioned.
4. **Catégorie** : Infrastructure et DevSecOps
5. **Langage** (principal détecté par GitHub) : Go
6. **Architecture technique** *(analyse)* : Outil déclaratif de provisionnement.
7. **Fonctionnalités principales** *(analyse, README)* : Provisionnement d'infrastructures.
8. **Niveau de maintenance** *(calculé)* : Très actif (354 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-27 (il y a 2 j) ; dernier push toutes branches 2026-11-27 (il y a 2 j). Étoiles : 50 396 ; créé le 2014-03-13.
10. **Licence** *(vérifiée)* : BUSL 1.1 (concédant : IBM). Lecture indicative : Conditions particulières : lecture attentive du texte et avis juridique avant usage.
11. **Possibilités d'intégration** *(analyse)* : Modules, CI.
12. **Dépendances** *(analyse)* : Fournisseurs cloud.
13. **Avantages** *(analyse)* : Très répandu.
14. **Limites** *(analyse)* : Licence BUSL 1.1 avec IBM comme concédant (texte de licence) : restrictions d'usage ; OpenTofu en est un fork ouvert (MPL-2.0).
15. **Intérêt stratégique** *(recommandation)* : Préférer OpenTofu pour éviter la restriction de licence. **Verdict : Surveiller ou écarter.**

### opentofu

1. **Nom du projet** : opentofu/opentofu
2. **URL officielle GitHub** : https://github.com/opentofu/opentofu
3. **Description** (GitHub, telle quelle) : OpenTofu lets you declaratively manage your cloud infrastructure.
4. **Catégorie** : Infrastructure et DevSecOps
5. **Langage** (principal détecté par GitHub) : Go
6. **Architecture technique** *(analyse)* : Outil d'infrastructure as code compatible avec la syntaxe Terraform (README).
7. **Fonctionnalités principales** *(analyse, README)* : Provisionnement déclaratif.
8. **Niveau de maintenance** *(calculé)* : Très actif (174 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-27 (il y a 2 j) ; dernier push toutes branches 2026-11-27 (il y a 2 j). Étoiles : 31 035 ; créé le 2023-08-16.
10. **Licence** *(vérifiée)* : MPL-2.0. Lecture indicative : Copyleft faible (au niveau du fichier ou de la bibliothèque) : à analyser selon l'usage.
11. **Possibilités d'intégration** *(analyse)* : CI, modules existants.
12. **Dépendances** *(analyse)* : Fournisseurs.
13. **Avantages** *(analyse)* : Licence MPL-2.0 ; gouvernance communautaire ; compatible avec la syntaxe Terraform.
14. **Limites** *(analyse)* : Écart possible avec Terraform à terme.
15. **Intérêt stratégique** *(recommandation)* : Choix par défaut de l'infrastructure as code. **Verdict : Adopter.**

### ansible

1. **Nom du projet** : ansible/ansible
2. **URL officielle GitHub** : https://github.com/ansible/ansible
3. **Description** (GitHub, telle quelle) : Ansible is a radically simple IT automation platform that makes your applications and systems easier to deploy and maintain. Automate everything from code deployment to network configuration to cloud management, in a language that approaches plain English, using SSH, with no agents to install on remote systems. https://docs.ansible.com.
4. **Catégorie** : Infrastructure et DevSecOps
5. **Langage** (principal détecté par GitHub) : Python
6. **Architecture technique** *(analyse)* : Moteur d'automatisation sans agent par SSH.
7. **Fonctionnalités principales** *(analyse, README)* : Configuration des serveurs, déploiements.
8. **Niveau de maintenance** *(calculé)* : Très actif (102 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-23 (il y a 6 j) ; dernier push toutes branches 2026-11-23 (il y a 6 j). Étoiles : 71 576 ; créé le 2012-03-06.
10. **Licence** *(vérifiée)* : GPL-3.0. Lecture indicative : Copyleft : usage comme outil externe en général possible ; obligations en cas d'embarquement ou de redistribution.
11. **Possibilités d'intégration** *(analyse)* : Playbooks, rôles.
12. **Dépendances** *(analyse)* : Python ; SSH.
13. **Avantages** *(analyse)* : Simple ; sans agent.
14. **Limites** *(analyse)* : Licence GPL-3.0 : outil d'exploitation, sans impact sur notre code.
15. **Intérêt stratégique** *(recommandation)* : Option pour durcir les hôtes de scan et déployer les agents. **Verdict : Intégrer (outil d'exploitation).**

### prometheus

1. **Nom du projet** : prometheus/prometheus
2. **URL officielle GitHub** : https://github.com/prometheus/prometheus
3. **Description** (GitHub, telle quelle) : The Prometheus monitoring system and time series database.
4. **Catégorie** : Infrastructure et DevSecOps
5. **Langage** (principal détecté par GitHub) : Go
6. **Architecture technique** *(analyse)* : Base de séries temporelles et collecteur par scrape.
7. **Fonctionnalités principales** *(analyse, README)* : Surveillance des services et des campagnes.
8. **Niveau de maintenance** *(calculé)* : Très actif (828 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-27 (il y a 2 j) ; dernier push toutes branches 2026-11-29 (il y a 0 j). Étoiles : 68 026 ; créé le 2012-11-24.
10. **Licence** *(vérifiée)* : Apache-2.0. Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : Exporters ; Alertmanager.
12. **Dépendances** *(analyse)* : Stockage disque.
13. **Avantages** *(analyse)* : Standard cloud-native ; licence Apache-2.0 (à confirmer).
14. **Limites** *(analyse)* : Stockage de long terme limité.
15. **Intérêt stratégique** *(recommandation)* : Métriques techniques et de campagnes. **Verdict : Adopter.**

### grafana

1. **Nom du projet** : grafana/grafana
2. **URL officielle GitHub** : https://github.com/grafana/grafana
3. **Description** (GitHub, telle quelle) : The open and composable observability and data visualization platform. Visualize metrics, logs, and traces from multiple sources like Prometheus, Loki, Elasticsearch, InfluxDB, Postgres and many more.
4. **Catégorie** : Infrastructure et DevSecOps
5. **Langage** (principal détecté par GitHub) : Go
6. **Architecture technique** *(analyse)* : Application de visualisation multi-sources.
7. **Fonctionnalités principales** *(analyse, README)* : Tableaux de bord d'exploitation et de suivi.
8. **Niveau de maintenance** *(calculé)* : Très actif (4 049 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-29 (il y a 0 j) ; dernier push toutes branches 2026-11-29 (il y a 0 j). Étoiles : 78 318 ; créé le 2013-12-11.
10. **Licence** *(vérifiée)* : AGPL-3.0. Lecture indicative : Copyleft réseau : ne pas embarquer ni modifier dans un service ; outil externe isolé seulement.
11. **Possibilités d'intégration** *(analyse)* : Provisionnement en code.
12. **Dépendances** *(analyse)* : Sources de données.
13. **Avantages** *(analyse)* : Standard ; riche.
14. **Limites** *(analyse)* : Licence AGPL-3.0 : acceptable pour un usage interne, à examiner si on l'embarque dans un produit livré.
15. **Intérêt stratégique** *(recommandation)* : Tableaux de bord internes ; ne pas l'intégrer au produit livré sans revue de licence. **Verdict : Intégrer (usage interne seulement, AGPL).**

### opentelemetry-collector

1. **Nom du projet** : open-telemetry/opentelemetry-collector
2. **URL officielle GitHub** : https://github.com/open-telemetry/opentelemetry-collector
3. **Description** (GitHub, telle quelle) : OpenTelemetry Collector
4. **Catégorie** : Infrastructure et DevSecOps
5. **Langage** (principal détecté par GitHub) : Go
6. **Architecture technique** *(analyse)* : Agent/collecteur neutre vis-à-vis des fournisseurs.
7. **Fonctionnalités principales** *(analyse, README)* : Collecte et acheminement de la télémétrie.
8. **Niveau de maintenance** *(calculé)* : Très actif (385 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-26 (il y a 3 j) ; dernier push toutes branches 2026-11-26 (il y a 3 j). Étoiles : 7 819 ; créé le 2019-05-09.
10. **Licence** *(vérifiée)* : Apache-2.0. Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : SDK multi-langages.
12. **Dépendances** *(analyse)* : Instrumentation des services.
13. **Avantages** *(analyse)* : Standard ouvert ; neutralité.
14. **Limites** *(analyse)* : Mise en œuvre à soigner.
15. **Intérêt stratégique** *(recommandation)* : Instrumentation de tous les services, pour l'audit de traçabilité. **Verdict : Adopter.**

### vault

1. **Nom du projet** : hashicorp/vault
2. **URL officielle GitHub** : https://github.com/hashicorp/vault
3. **Description** (GitHub, telle quelle) : A tool for secrets management, encryption as a service, and privileged access management
4. **Catégorie** : Infrastructure et DevSecOps
5. **Langage** (principal détecté par GitHub) : Go
6. **Architecture technique** *(analyse)* : Serveur de secrets avec chiffrement, politiques et audit.
7. **Fonctionnalités principales** *(analyse, README)* : Stockage et rotation de secrets, clés d'API des fournisseurs.
8. **Niveau de maintenance** *(calculé)* : Très actif (846 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-25 (il y a 4 j) ; dernier push toutes branches 2026-11-25 (il y a 4 j). Étoiles : 36 576 ; créé le 2015-02-25.
10. **Licence** *(vérifiée)* : BUSL 1.1 (concédant : IBM). Lecture indicative : Conditions particulières : lecture attentive du texte et avis juridique avant usage.
11. **Possibilités d'intégration** *(analyse)* : API, agents, intégration Kubernetes.
12. **Dépendances** *(analyse)* : Stockage ; haute disponibilité.
13. **Avantages** *(analyse)* : Très complet.
14. **Limites** *(analyse)* : Licence BUSL 1.1 avec IBM comme concédant (texte de licence) ; OpenBao en est le fork ouvert (MPL-2.0).
15. **Intérêt stratégique** *(recommandation)* : Préférer OpenBao pour les secrets, ou un service géré. **Verdict : Surveiller ou écarter.**


## K. Contrôles de sécurité de la plateforme (autorisation, isolation, secrets, identité)

### openbao

1. **Nom du projet** : openbao/openbao
2. **URL officielle GitHub** : https://github.com/openbao/openbao
3. **Description** (GitHub, telle quelle) : OpenBao is a software solution to manage, store, and distribute sensitive data including secrets, certificates, and keys.
4. **Catégorie** : Contrôles de sécurité de la plateforme (autorisation, isolation, secrets, identité)
5. **Langage** (principal détecté par GitHub) : Go
6. **Architecture technique** *(analyse)* : Serveur de secrets compatible, gouvernance communautaire (README : politique de divulgation responsable).
7. **Fonctionnalités principales** *(analyse, README)* : Stockage, rotation et audit de secrets.
8. **Niveau de maintenance** *(calculé)* : Très actif (356 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-26 (il y a 3 j) ; dernier push toutes branches 2026-11-26 (il y a 3 j). Étoiles : 9 315 ; créé le 2023-11-09.
10. **Licence** *(vérifiée)* : MPL-2.0. Lecture indicative : Copyleft faible (au niveau du fichier ou de la bibliothèque) : à analyser selon l'usage.
11. **Possibilités d'intégration** *(analyse)* : API Vault-compatible ; Kubernetes.
12. **Dépendances** *(analyse)* : Stockage ; haute disponibilité.
13. **Avantages** *(analyse)* : Licence MPL-2.0 ; compatible avec l'écosystème Vault ; actif.
14. **Limites** *(analyse)* : Projet plus jeune ; fonctions entreprise absentes.
15. **Intérêt stratégique** *(recommandation)* : Solution de secrets par défaut de la plateforme. **Verdict : Adopter.**

### opa

1. **Nom du projet** : open-policy-agent/opa
2. **URL officielle GitHub** : https://github.com/open-policy-agent/opa
3. **Description** (GitHub, telle quelle) : Open Policy Agent (OPA) is an open source, general-purpose policy engine.
4. **Catégorie** : Contrôles de sécurité de la plateforme (autorisation, isolation, secrets, identité)
5. **Langage** (principal détecté par GitHub) : Go
6. **Architecture technique** *(analyse)* : Moteur de politiques à usage général, projet CNCF gradué (README).
7. **Fonctionnalités principales** *(analyse, README)* : Décisions d'autorisation : périmètre autorisé, approbations, listes blanches, limites.
8. **Niveau de maintenance** *(calculé)* : Très actif (448 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-27 (il y a 2 j) ; dernier push toutes branches 2026-11-28 (il y a 1 j). Étoiles : 12 542 ; créé le 2015-12-28.
10. **Licence** *(vérifiée)* : Apache-2.0. Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : API REST, bibliothèque Go, Wasm.
12. **Dépendances** *(analyse)* : Aucune ; sidecar ou bibliothèque.
13. **Avantages** *(analyse)* : Politiques en code, testables et versionnées ; adapté au contrôle de périmètre.
14. **Limites** *(analyse)* : Courbe d'apprentissage de Rego ; gouvernance des politiques à organiser.
15. **Intérêt stratégique** *(recommandation)* : Cœur du contrôle de périmètre et des autorisations d'opérations sensibles. **Verdict : Adopter.**

### keycloak

1. **Nom du projet** : keycloak/keycloak
2. **URL officielle GitHub** : https://github.com/keycloak/keycloak
3. **Description** (GitHub, telle quelle) : Open Source Identity and Access Management For Modern Applications and Services
4. **Catégorie** : Contrôles de sécurité de la plateforme (autorisation, isolation, secrets, identité)
5. **Langage** (principal détecté par GitHub) : Java
6. **Architecture technique** *(analyse)* : Serveur d'identité (Java) avec fédération, authentification forte, gestion des utilisateurs (README).
7. **Fonctionnalités principales** *(analyse, README)* : SSO, OIDC, SAML, MFA, rôles.
8. **Niveau de maintenance** *(calculé)* : Très actif (967 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-27 (il y a 2 j) ; dernier push toutes branches 2026-11-29 (il y a 0 j). Étoiles : 38 120 ; créé le 2013-07-02.
10. **Licence** *(vérifiée)* : Apache-2.0. Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : OIDC/SAML, API d'administration.
12. **Dépendances** *(analyse)* : Base de données ; Java.
13. **Avantages** *(analyse)* : Mature ; licence Apache-2.0 ; évite de développer l'identité soi-même.
14. **Limites** *(analyse)* : Exploitation Java lourde.
15. **Intérêt stratégique** *(recommandation)* : Brique d'identité de l'User Management. **Verdict : Adopter.**

### gvisor

1. **Nom du projet** : gvisor/gvisor
2. **URL officielle GitHub** : https://github.com/gvisor/gvisor
3. **Description** (GitHub, telle quelle) : Application Kernel for Containers
4. **Catégorie** : Contrôles de sécurité de la plateforme (autorisation, isolation, secrets, identité)
5. **Langage** (principal détecté par GitHub) : Go
6. **Architecture technique** *(analyse)* : Noyau en espace utilisateur écrit en Go, couche d'isolation forte entre applications et hôte (README).
7. **Fonctionnalités principales** *(analyse, README)* : Exécution isolée d'outils tiers non fiables.
8. **Niveau de maintenance** *(calculé)* : Très actif (2 151 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-29 (il y a 0 j) ; dernier push toutes branches 2026-11-29 (il y a 0 j). Étoiles : 20 151 ; créé le 2018-04-26.
10. **Licence** *(vérifiée)* : Apache-2.0. Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : Runtime OCI pour Docker/Kubernetes.
12. **Dépendances** *(analyse)* : Runtime runsc ; Linux.
13. **Avantages** *(analyse)* : Isolation renforcée pour des outils exposés à des contenus hostiles ; licence Apache-2.0.
14. **Limites** *(analyse)* : Surcoût de performance et compatibilité système partielle.
15. **Intérêt stratégique** *(recommandation)* : Isolation par défaut des workers qui exécutent les outils. **Verdict : Adopter.**

### firecracker

1. **Nom du projet** : firecracker-microvm/firecracker
2. **URL officielle GitHub** : https://github.com/firecracker-microvm/firecracker
3. **Description** (GitHub, telle quelle) : Secure and fast microVMs for serverless computing.
4. **Catégorie** : Contrôles de sécurité de la plateforme (autorisation, isolation, secrets, identité)
5. **Langage** (principal détecté par GitHub) : Rust
6. **Architecture technique** *(analyse)* : Technologie de virtualisation pour charges multi-tenant minimalistes (README).
7. **Fonctionnalités principales** *(analyse, README)* : Isolation matérielle des exécutions par campagne.
8. **Niveau de maintenance** *(calculé)* : Très actif (642 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-27 (il y a 2 j) ; dernier push toutes branches 2026-11-27 (il y a 2 j). Étoiles : 38 271 ; créé le 2017-10-19.
10. **Licence** *(vérifiée)* : Apache-2.0. Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : API ; orchestrateurs.
12. **Dépendances** *(analyse)* : KVM ; Linux.
13. **Avantages** *(analyse)* : Isolation forte ; démarrage rapide ; licence Apache-2.0.
14. **Limites** *(analyse)* : Exploitation spécialisée ; nécessite la virtualisation matérielle.
15. **Intérêt stratégique** *(recommandation)* : Option d'isolation maximale pour les tâches les plus sensibles, en phase 4. **Verdict : Étudier (inspiration).**

### sops

1. **Nom du projet** : getsops/sops
2. **URL officielle GitHub** : https://github.com/getsops/sops
3. **Description** (GitHub, telle quelle) : Simple and flexible tool for managing secrets
4. **Catégorie** : Contrôles de sécurité de la plateforme (autorisation, isolation, secrets, identité)
5. **Langage** (principal détecté par GitHub) : Go
6. **Architecture technique** *(analyse)* : Éditeur de fichiers chiffrés (YAML, JSON, ENV, INI) avec KMS cloud, age, PGP (README).
7. **Fonctionnalités principales** *(analyse, README)* : Secrets de configuration versionnés dans Git sans les exposer.
8. **Niveau de maintenance** *(calculé)* : Actif (26 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-23 (il y a 6 j) ; dernier push toutes branches 2026-11-23 (il y a 6 j). Étoiles : 23 900 ; créé le 2015-08-13.
10. **Licence** *(vérifiée)* : MPL-2.0. Lecture indicative : Copyleft faible (au niveau du fichier ou de la bibliothèque) : à analyser selon l'usage.
11. **Possibilités d'intégration** *(analyse)* : CLI ; GitOps.
12. **Dépendances** *(analyse)* : Clés KMS/age.
13. **Avantages** *(analyse)* : Simple ; adapté au GitOps ; licence MPL-2.0.
14. **Limites** *(analyse)* : Gestion des clés à organiser.
15. **Intérêt stratégique** *(recommandation)* : Pour les secrets de déploiement ; complète OpenBao. **Verdict : Intégrer (outil d'exploitation).**


## J. Reporting et gestion des vulnérabilités

### django-DefectDojo

1. **Nom du projet** : DefectDojo/django-DefectDojo
2. **URL officielle GitHub** : https://github.com/DefectDojo/django-DefectDojo
3. **Description** (GitHub, telle quelle) : Open-Source Unified Vulnerability Management, DevSecOps & ASPM
4. **Catégorie** : Reporting et gestion des vulnérabilités
5. **Langage** (principal détecté par GitHub) : Python
6. **Architecture technique** *(analyse)* : Application Django ; importe les résultats de nombreux scanners, déduplique, suit les corrections ; versions Community et Pro (README).
7. **Fonctionnalités principales** *(analyse, README)* : Gestion de produits et engagements, importation de rapports, suivi, métriques.
8. **Niveau de maintenance** *(calculé)* : Très actif (1 098 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-23 (il y a 6 j) ; dernier push toutes branches 2026-11-29 (il y a 0 j). Étoiles : 5 295 ; créé le 2015-02-19.
10. **Licence** *(vérifiée)* : BSD-3-Clause. Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : API REST ; importeurs pour de nombreux outils.
12. **Dépendances** *(analyse)* : Django ; PostgreSQL ; Celery ; Redis.
13. **Avantages** *(analyse)* : Licence BSD-3-Clause ; très actif ; adopté ; évite de développer un gestionnaire de vulnérabilités.
14. **Limites** *(analyse)* : Fonctions avancées réservées à l'édition Pro ; imposer son modèle de données.
15. **Intérêt stratégique** *(recommandation)* : Candidat prioritaire pour le suivi des corrections et le tableau de bord RSSI, ou source d'inspiration. **Verdict : Intégrer (outil externe isolé).**

### faraday

1. **Nom du projet** : infobyte/faraday
2. **URL officielle GitHub** : https://github.com/infobyte/faraday
3. **Description** (GitHub, telle quelle) : Open-source and AI-powered cybersecurity tools for offensive security, vulnerability management, and autonomous pentesting. Built by hackers in Latin America, used worldwide.
4. **Catégorie** : Reporting et gestion des vulnérabilités
5. **Langage** (principal détecté par GitHub) : Python
6. **Architecture technique** *(analyse)* : Application Python avec client et serveur ; README : outils de sécurité offensive et gestion de vulnérabilités assistés par IA.
7. **Fonctionnalités principales** *(analyse, README)* : Centralisation de résultats d'outils, collaboration, rapports.
8. **Niveau de maintenance** *(calculé)* : Très actif (226 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-27 (il y a 2 j) ; dernier push toutes branches 2026-11-27 (il y a 2 j). Étoiles : 6 991 ; créé le 2013-11-06.
10. **Licence** *(vérifiée)* : GPL-3.0. Lecture indicative : Copyleft : usage comme outil externe en général possible ; obligations en cas d'embarquement ou de redistribution.
11. **Possibilités d'intégration** *(analyse)* : API REST ; plugins pour de nombreux outils.
12. **Dépendances** *(analyse)* : Python ; PostgreSQL.
13. **Avantages** *(analyse)* : Nombreux plugins ; équipes de pentest.
14. **Limites** *(analyse)* : Licence GPL-3.0 pour l'édition communautaire ; fonctions avancées commerciales.
15. **Intérêt stratégique** *(recommandation)* : Alternative ou complément à DefectDojo ; comparer lors de la matrice. **Verdict : Étudier (inspiration).**

### dradis-ce

1. **Nom du projet** : dradis/dradis-ce
2. **URL officielle GitHub** : https://github.com/dradis/dradis-ce
3. **Description** (GitHub, telle quelle) : Dradis Community Edition: open-source pentest reporting and collaboration. Import Burp, Nessus, Nmap and more, then export the report.
4. **Catégorie** : Reporting et gestion des vulnérabilités
5. **Langage** (principal détecté par GitHub) : Ruby
6. **Architecture technique** *(analyse)* : Application Ruby on Rails auto-hébergée ; importe les sorties de Burp, Nessus, Nmap, etc. (README).
7. **Fonctionnalités principales** *(analyse, README)* : Centralisation d'un engagement et génération de rapports.
8. **Niveau de maintenance** *(calculé)* : Très actif (438 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-27 (il y a 2 j) ; dernier push toutes branches 2026-11-27 (il y a 2 j). Étoiles : 849 ; créé le 2016-01-20.
10. **Licence** *(vérifiée)* : GPL-2.0. Lecture indicative : Copyleft : usage comme outil externe en général possible ; obligations en cas d'embarquement ou de redistribution.
11. **Possibilités d'intégration** *(analyse)* : Importeurs de sorties d'outils.
12. **Dépendances** *(analyse)* : Ruby on Rails.
13. **Avantages** *(analyse)* : Gratuit depuis 2007 ; orienté rapports de pentest.
14. **Limites** *(analyse)* : Licence GPL-2.0 ; moins orienté suivi des corrections.
15. **Intérêt stratégique** *(recommandation)* : Inspiration pour le modèle d'engagement et de rapport. **Verdict : Étudier (inspiration).**

### Serpico

1. **Nom du projet** : BuffaloWill/Serpico
2. **URL officielle GitHub** : https://github.com/BuffaloWill/Serpico
3. **Description** (GitHub, telle quelle) : SimplE RePort wrIting and COllaboration tool
4. **Catégorie** : Reporting et gestion des vulnérabilités
5. **Langage** (principal détecté par GitHub) : JavaScript
6. **Architecture technique** *(analyse)* : Application Ruby de rédaction et de collaboration de rapports.
7. **Fonctionnalités principales** *(analyse, README)* : Création de rapports de test d'intrusion.
8. **Niveau de maintenance** *(calculé)* : Archivé (lecture seule)
9. **Dernière activité connue** *(vérifiée)* : dernier push toutes branches 2020-05-03 (il y a 2401 j). Étoiles : 1 113 ; créé le 2013-02-04.
10. **Licence** *(vérifiée)* : Aucun fichier de licence lu ; dépôt archivé. Lecture indicative : Conditions particulières : lecture attentive du texte et avis juridique avant usage.
11. **Possibilités d'intégration** *(analyse)* : Hors maintenance.
12. **Dépendances** *(analyse)* : Ruby.
13. **Avantages** *(analyse)* : Historique utile comme référence de conception.
14. **Limites** *(analyse)* : Dépôt archivé en lecture seule depuis le 9 avril 2020 (annonce de l'auteur dans le README) : plus de correctifs de sécurité ; aucun fichier de licence lu.
15. **Intérêt stratégique** *(recommandation)* : À écarter : choisir SysReptor, Dradis ou DefectDojo. **Verdict : Surveiller ou écarter.**

### sysreptor

1. **Nom du projet** : Syslifters/sysreptor
2. **URL officielle GitHub** : https://github.com/Syslifters/sysreptor
3. **Description** (GitHub, telle quelle) : A customizable and powerful penetration testing reporting platform for offensive security professionals. Simplify, customize, and automate your pentest reports with ease.
4. **Catégorie** : Reporting et gestion des vulnérabilités
5. **Langage** (principal détecté par GitHub) : Python
6. **Architecture technique** *(analyse)* : Application web de création de rapports avec modèles personnalisables (README).
7. **Fonctionnalités principales** *(analyse, README)* : Conception de modèles de rapports, rédaction collaborative, exports.
8. **Niveau de maintenance** *(calculé)* : Très actif (361 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-27 (il y a 2 j) ; dernier push toutes branches 2026-11-27 (il y a 2 j). Étoiles : 2 630 ; créé le 2022-08-25.
10. **Licence** *(vérifiée)* : SysReptor Community License 1.1 (personnalisée). Lecture indicative : Conditions particulières : lecture attentive du texte et avis juridique avant usage.
11. **Possibilités d'intégration** *(analyse)* : Modèles, API (à confirmer).
12. **Dépendances** *(analyse)* : À confirmer (Docker).
13. **Avantages** *(analyse)* : Conçu pour les rapports ; personnalisation poussée.
14. **Limites** *(analyse)* : Licence personnalisée « SysReptor Community License 1.1 » : à faire valider juridiquement avant tout usage dans un produit ; édition Pro distincte.
15. **Intérêt stratégique** *(recommandation)* : À étudier pour le moteur de rapports, après lecture de la licence. **Verdict : Étudier (inspiration).**

### WeasyPrint

1. **Nom du projet** : Kozea/WeasyPrint
2. **URL officielle GitHub** : https://github.com/Kozea/WeasyPrint
3. **Description** (GitHub, telle quelle) : The awesome document factory
4. **Catégorie** : Reporting et gestion des vulnérabilités
5. **Langage** (principal détecté par GitHub) : Python
6. **Architecture technique** *(analyse)* : Moteur de rendu Python convertissant HTML/CSS en PDF (README).
7. **Fonctionnalités principales** *(analyse, README)* : Rapports PDF, factures, tickets.
8. **Niveau de maintenance** *(calculé)* : Très actif (119 commits en 90 j)
9. **Dernière activité connue** *(vérifiée)* : dernier commit (branche par défaut) 2026-11-28 (il y a 1 j) ; dernier push toutes branches 2026-11-28 (il y a 1 j). Étoiles : 9 815 ; créé le 2011-08-09.
10. **Licence** *(vérifiée)* : BSD-3-Clause. Lecture indicative : Permissive : intégrable commercialement en conservant les mentions.
11. **Possibilités d'intégration** *(analyse)* : Bibliothèque Python.
12. **Dépendances** *(analyse)* : Python ; bibliothèques graphiques.
13. **Avantages** *(analyse)* : Licence BSD-3-Clause ; sans navigateur ; maîtrise de la mise en page par CSS.
14. **Limites** *(analyse)* : Rendu CSS partiel sur certaines propriétés ; peu adapté aux pages très dynamiques.
15. **Intérêt stratégique** *(recommandation)* : Moteur PDF du Reporting Engine, avec modèles HTML communs aux rapports web. **Verdict : Adopter.**
