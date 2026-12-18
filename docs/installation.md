# Installation et environnement de développement

[Retour au README principal](../README.md)

## Prérequis

Versions observées dans les environnements de formation (et non exigences
universelles) :

| Composant | Windows | macOS ARM64 |
| --- | --- | --- |
| Python | 3.12.7 | 3.12.16 |
| pip | 26.3 | 26.3.1 |
| Django | 5.2.20 LTS | 5.2.20 LTS |
| python-dotenv | 1.2.4 | 1.2.4 |
| SQLite | Base locale | 3.55.0 observé |
| uv | Non utilisé dans la procédure | 0.13.17 observé |

Les cinq dépendances épinglées ont été confirmées dans le venv macOS :
asgiref 3.13.0, Django 5.2.20, python-dotenv 1.2.4, sqlparse 0.6.1 et
tzdata 2026.6 (métadonnées installées, sans import).

Git, Bash et VS Code sont utilisés pendant le développement. Les versions des
dépendances Python sont définies dans [`requirements.txt`](../requirements.txt).

## Récupération du projet

```bash
git clone https://github.com/NaoDevWeb31/openclassrooms-python-django.git
cd openclassrooms-python-django
```

Toutes les commandes d’installation sont données depuis la racine, sauf
indication contraire.

## Environnement virtuel

### Windows — Git Bash

```bash
py -3.12 -m venv .venv
source .venv/Scripts/activate
```

### macOS — Python déjà installé

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

### macOS ARM64 — alternative uv validée

Si Python 3.12 n’est pas disponible, installer uv selon sa
[documentation officielle](https://docs.astral.sh/uv/getting-started/installation/).
La méthode utilisée pendant la migration macOS était :

```bash
curl -LsSf https://astral.sh/uv/install.sh | env UV_NO_MODIFY_PATH=1 sh
"$HOME/.local/bin/uv" venv --python 3.12 --seed .venv
source .venv/bin/activate
```

Cette procédure ne nécessite pas de modifier le Python global. Voir
[Dépannage](troubleshooting.md) pour l’incident Homebrew.

## Installation des dépendances

```bash
python -m pip install -r requirements.txt
python --version
python -m django --version
python -m pip check
```

Dans VS Code, sélectionner l’interpréteur de `.venv`. L’environnement virtuel
doit être activé dans le terminal utilisé pour les commandes.

## Configuration locale

### Variables d’environnement

Sur une nouvelle installation uniquement, créer `.env` à partir du modèle
versionné. Si le fichier existe, le conserver.

```bash
if [ ! -e .env ] && [ ! -L .env ]; then cp .env.example .env; fi
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Reporter la clé obtenue dans le fichier local :

```dotenv
DJANGO_SECRET_KEY="votre_cle_secrete_generee"
```

Le fichier `.env` réel est ignoré par Git ; `.env.example` est versionné
comme modèle destiné à ne contenir aucune valeur sensible. Ne jamais publier
la valeur réelle. Le projet charge le fichier `.env` à la
racine via python-dotenv. La configuration est destinée au développement local
(voir [Architecture](architecture.md)).

### Base de données SQLite

`merchex/db.sqlite3` est locale et non versionnée. Une base neuve doit être
initialisée ; une base existante ne doit pas être écrasée pour synchroniser le
code.

## Initialisation de Django

Depuis le répertoire contenant `manage.py` :

```bash
cd merchex
python manage.py migrate
```

La commande applique les migrations disponibles et crée le schéma SQLite si
nécessaire. Pour créer un compte administrateur sur une installation qui n’en
possède pas :

```bash
python manage.py createsuperuser
```

Renseigner l’identifiant, l’adresse électronique facultative et le mot de passe.
Le compte est stocké dans la base locale et n’est pas partagé par Git.
L’administration est accessible à `/admin/` avec les permissions appropriées.

### Données de démonstration

Les migrations créent les tables mais pas ces six objets. Exécuter uniquement
sur une base ne contenant pas déjà les données de démonstration, après
vérification, pour éviter les doublons.

```bash
python manage.py shell
```

```python
from listings.models import Band, Listing

Band.objects.create(
    name='De La Soul', genre=Band.Genre.HIP_HOP,
    biography='', year_formed=1987,
)
Band.objects.create(
    name='Cut Copy', genre=Band.Genre.SYNTH_POP,
    biography='', year_formed=2001,
)
Band.objects.create(
    name='Foo Fighters', genre=Band.Genre.ALTERNATIVE_ROCK,
    biography='', year_formed=1994,
)
Listing.objects.create(
    title='Affiche ORIGINALE de la tournée de De La Soul - Fillmore Auditorium San Francisco novembre 2001',
    type=Listing.Types.POSTERS, year=2001,
)
Listing.objects.create(
    title='T-shirt du concert de Cut Copy, tournée Free Your Mind, 2013',
    type=Listing.Types.CLOTHING, year=2013,
)
Listing.objects.create(
    title='Foo Fighters - l’affiche promo du single Big Me, fin des années 90',
    type=Listing.Types.POSTERS,
)
exit()
```

Les annonces sont créées sans groupe associé ; cela permet de vérifier les cas
sans relation. Les associations peuvent être ajoutées via l’ORM ou
l’administration, sous réserve des règles de validation. Ces exemples de
création ne sont pas un instantané exhaustif des attributs historiques après les
exercices. Les identifiants générés dépendent de la base locale.

## Lancement de l’application

Toujours depuis `merchex/` :

```bash
python manage.py check
python manage.py runserver
```

Le serveur écoute localement sur `http://127.0.0.1:8000/`. Utiliser `/bands/`,
`/listings/`, `/about-us/`, `/contact-us/` ou `/admin/`. Les liens de
l’application donnent accès aux détails et formulaires ; voir [CRUD](crud.md).
La racine `/` n’a pas de route applicative dédiée dans l’état vérifié.

Arrêt du serveur : `Ctrl+C`.

## Synchronisation entre Windows et macOS

Git synchronise le code, les migrations, les exemples de configuration et la
documentation versionnée. Il ne synchronise pas automatiquement :

- `.venv/`, `.env` et `merchex/db.sqlite3` ;
- les fichiers Python générés, les fichiers temporaires et les sauvegardes
  externes ;
- les comptes administrateurs et les fichiers locaux ignorés.

Une modification non commitée d’un fichier suivi (par exemple
`.vscode/settings.json`) est différente d’un fichier ignoré. Le paramètre
`python-envs.pythonProjects` ajouté localement sous Windows ne figure pas dans
la configuration du commit 20 ; ne pas le reproduire automatiquement sur Mac.

Avant de changer de poste, publier uniquement les changements validés. Sur le
poste de reprise, depuis la racine du repository, vérifier la branche et
l’état du travail local avant de récupérer le code :

```bash
git status -sb
git fetch origin
git pull --ff-only
```

Ne pas forcer une fusion en présence de modifications locales. Si des données
doivent être transférées, préserver une sauvegarde et vérifier la configuration
et l’intégrité de la base séparément. Ne pas restaurer une base simplement pour
reproduire des identifiants de test.

## Vérification de l’installation

Voir [Tests et vérifications](testing.md#contrôles-de-lenvironnement) pour les
commandes système, dépendances et migrations. Les vérifications de reprise sur
les deux postes ont confirmé le fonctionnement de l’environnement virtuel et
l’absence de migration à appliquer.

## Ressources complémentaires

- [Architecture](architecture.md)
- [Tests et vérifications](testing.md)
- [Dépannage](troubleshooting.md)
