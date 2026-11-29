# -*- coding: utf-8 -*-
# Corrections issues de la lecture des textes de licence (faits vérifiés) et fiches complémentaires.
from notes_a import n, N
import notes_c, notes_g  # noqa: F401  (remplissent N)

def upd(k, **kw):
    N[k].update(kw)

# --- Licences lues dans les fichiers (voir LIC dans build_catalog.py) : on retire les "à confirmer"
upd("owasp-amass/amass", cons="Cadence de commits nettement plus faible que les outils ProjectDiscovery ; GitHub ne reconnaît pas automatiquement sa licence (le texte indique Apache 2.0).")
upd("laramies/theHarvester", cons="Licence GPL-2.0 : à examiner avant embarquement ; la collecte d'e-mails et de noms de personnes soulève des enjeux de données personnelles.")
upd("testssl/testssl.sh", deps="Bash et OpenSSL ; accès réseau vers la cible.", cons="Licence GPL-2.0 ; dépend du OpenSSL du système ; outil shell, moins aisé à embarquer.")
upd("smicallef/spiderfoot", cons="Aucune activité récente sur la branche par défaut dans nos relevés (dernier push il y a plus de sept mois) ; aucune garantie de maintenance ; la collecte peut inclure des données personnelles.")
upd("projectdiscovery/nuclei-templates", cons="Contenu tiers à auditer avant exécution en production (risque de chaîne d'approvisionnement) ; certains templates sont actifs ou intrusifs.")
upd("cisagov/vulnrichment", pros="Aide à la priorisation ; source gouvernementale ; dépôt versé au domaine public (CC0-1.0).")
upd("CVEProject/cvelistV5", cons="Données brutes sans priorisation ; aucun fichier de licence dans le dépôt : lire les conditions d'utilisation CVE avant redistribution.")
upd("greenbone/gvmd", cons="Licence AGPL-3.0 : à n'exécuter que comme service isolé, sans l'embarquer ; pile à plusieurs composants.")
upd("greenbone/openvas-scanner", cons="Licence GPL-2.0 ; déploiement et maintenance lourds ; flux de tests communautaire distinct du flux entreprise (conditions à vérifier auprès de Greenbone).")
upd("sullo/nikto", pros="Simple ; connu ; code sous GPL-3.0.",
    cons="Les fichiers de base de données ne sont pas sous GPL : ils ne peuvent être distribués qu'avec le paquet officiel et uniquement pour Nikto (COPYING) ; politique d'usage commercial publiée par l'auteur. Très bruyant, détection moderne limitée.")
upd("sqlmapproject/sqlmap", cons="Licence GPL-2.0 ou ultérieure avec clarifications : l'auteur considère comme œuvre dérivée toute application qui exécute sqlmap et analyse ses résultats, et vend des licences alternatives. Fonction d'exploitation à garder derrière validation humaine.",
    interest="À écarter de l'orchestration automatique : l'usage prévu (exécuter et analyser les résultats) tombe dans la définition d'œuvre dérivée de l'auteur ; licence commerciale à négocier ou exclusion.")
upd("OWASP/wstg", cons="Documentation : n'automatise rien ; licence de contenu CC-BY-SA-4.0 (partage à l'identique si le texte est réutilisé).")
upd("celery/celery", deps="Broker (RabbitMQ ou Redis) et backend de résultats optionnel ; licence BSD-3-Clause.")
upd("rabbitmq/rabbitmq-server", cons="Serveur et plugins de niveau 1 sous MPL-2.0, certains fichiers OCF sous Apache-2.0 (texte de licence) ; exploitation d'un cluster à prévoir.")
upd("redis/redis", cons="Licence : à partir de Redis 8, au choix RSALv2, SSPLv1 ou AGPLv3 ; les versions 7.2 et antérieures restent sous BSD-3 (LICENSE.txt). RSALv2 et SSPL ne sont pas des licences open source standard.",
    interest="Utiliser pour cache et limitation de débit uniquement après revue de licence ; Valkey (fork BSD-3-Clause) évite la question.")
upd("n8n-io/n8n", cons="Sustainable Use License : usage pour ses propres besoins internes ou non commercial ; distribution uniquement gratuite et non commerciale ; fichiers « .ee. » sous licence entreprise (LICENSE.md). Incompatible avec un produit commercialisé.",
    interest="À réserver aux automatisations internes ; à exclure comme composant du produit commercialisé.")
upd("rapid7/metasploit-framework", pros="Référence mondiale ; très actif ; licence BSD-3-Clause (fichier COPYRIGHT).")
upd("mitre-attack/attack-stix-data", cons="La licence MITRE autorise l'usage recherche, développement et commercial à condition de reproduire le copyright et la licence ; volume de données.")
upd("BerriAI/litellm", cons="MIT hors du répertoire litellm/enterprise (licence entreprise) ; couche supplémentaire à sécuriser et à exploiter.")
upd("pgvector/pgvector", pros="Réduit le nombre de services ; transactions communes avec les données métier ; PostgreSQL License.")
upd("postgres/postgres", pros="PostgreSQL License permissive (fichier COPYRIGHT) ; fiabilité ; un seul moteur pour relationnel, JSON, vecteurs et files.")
upd("mongodb/mongo", cons="Serveur sous SSPL v1 (LICENSE-Community.txt), licence que l'OSI ne reconnaît pas comme open source : risque pour une offre de service ; PostgreSQL/JSONB couvre le besoin.")
upd("elastic/elasticsearch", cons="Triple licence : AGPL-3.0 seule, SSPL v1 ou Elastic License 2.0 (certaines parties en Apache 2.0) ; coût d'exploitation.")
upd("hashicorp/terraform", cons="Licence BUSL 1.1 avec IBM comme concédant (texte de licence) : restrictions d'usage ; OpenTofu en est un fork ouvert (MPL-2.0).")
upd("hashicorp/vault", cons="Licence BUSL 1.1 avec IBM comme concédant (texte de licence) ; OpenBao en est le fork ouvert (MPL-2.0).")
upd("opentofu/opentofu", pros="Licence MPL-2.0 ; gouvernance communautaire ; compatible avec la syntaxe Terraform.")
upd("openbao/openbao", pros="Licence MPL-2.0 ; compatible avec l'écosystème Vault ; actif.")
upd("getsops/sops", pros="Simple ; adapté au GitOps ; licence MPL-2.0.")
upd("Syslifters/sysreptor", cons="Licence personnalisée « SysReptor Community License 1.1 » : à faire valider juridiquement avant tout usage dans un produit ; édition Pro distincte.")
upd("grafana/grafana", cons="Licence AGPL-3.0 : acceptable pour un usage interne, à examiner si on l'embarque dans un produit livré.")
upd("opensearch-project/OpenSearch", pros="Licence Apache-2.0 ; adapté à l'indexation des résultats et journaux d'audit.")
upd("qdrant/qdrant", pros="Licence Apache-2.0 ; performante.")
upd("keycloak/keycloak", pros="Mature ; licence Apache-2.0 ; évite de développer l'identité soi-même.")
upd("DefectDojo/django-DefectDojo", pros="Licence BSD-3-Clause ; très actif ; adopté ; évite de développer un gestionnaire de vulnérabilités.")
upd("Kozea/WeasyPrint", pros="Licence BSD-3-Clause ; sans navigateur ; maîtrise de la mise en page par CSS.")
upd("BuffaloWill/Serpico", cons="Dépôt archivé en lecture seule depuis le 9 avril 2020 (annonce de l'auteur dans le README) : plus de correctifs de sécurité ; aucun fichier de licence lu.")
upd("zaproxy/zaproxy", cons="Scan actif intrusif : à limiter aux cibles autorisées ; le README indique « by Checkmarx » : suivre la gouvernance.")
upd("1N3/Sn1per", cons="LICENCE (texte du dépôt) : la clause (3) interdit de créer un produit ou service à partir d'une partie du code, payant ou gratuit ; la clause (2) interdit de le rebaptiser. Architecture shell difficile à industrialiser.")
upd("yogeshojha/rengine", cons="Licence GPL-3.0 ; le langage principal affiché par GitHub (HTML) est trompeur ; orientation bug bounty plus que gouvernance d'entreprise ; commits non indexés par la recherche GitHub, activité à confirmer par les PR fusionnées.")
upd("GreyDGL/PentestGPT", cons="Dernier commit il y a plus de quatre mois dans nos relevés ; un agent qui enchaîne des actions offensives est à haut risque ; les sorties d'un LLM ne sont pas des preuves.")

# --- Nouvelle fiche : SDK officiel de la Plateforme Censys
N["censys/censys-sdk-python"] = n("SDK Python pour la Plateforme Censys (successeur du SDK historique)",
 "Bibliothèque Python ; le README du SDK historique renvoie vers ce nouveau SDK et vers le CLI « cencli » pour la Plateforme Censys.",
 "Accès aux API de la Plateforme Censys depuis Python.",
 "Python ; compte et clé d'API Censys (service commercial).",
 "Bibliothèque importable ; CLI officiel cencli (Go, Apache-2.0).",
 "Cible de migration officielle ; licence MIT ; activité récente.",
 "Dépôt très jeune et peu suivi (11 étoiles) : stabilité d'API à valider ; dépendance à un service commercial.",
 "Base du connecteur Censys de la découverte passive, à valider par un prototype.", "integrer")
N["censys/censys-python"].update(tier="surveiller")

# --- Corrections après recoupement avec les mesures de maintenance et de création
upd("pablosnt/rekono", pros="Modèle de pipeline « outils vers résultats » ; projet actif (créé en 2021).")
upd("j3ssie/osmedeus", pros="Licence MIT ; actif (28 commits en 90 jours) ; approche déclarative et exécution isolée proches de nos besoins.",
    cons="Gouvernance et nombre de mainteneurs à vérifier ; couplé à ses propres conventions de workflow.")
