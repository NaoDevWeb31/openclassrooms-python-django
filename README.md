# Merch Exchange

Application web pédagogique consacrée aux objets musicaux de collection,
réalisée dans le cadre du cours **Débutez avec le framework Django**
d’OpenClassrooms, suivi via EdFlex.

**Statut :** cours officiel terminé ; application de développement local.

## Présentation

Le projet met en pratique l’architecture Model–View–Template (MVT), l’ORM
Django, les migrations, les formulaires et la gestion des données à travers deux
modèles : `Band` et `Listing`.

## Fonctionnalités

| Périmètre | Fonctionnalités |
| --- | --- |
| Groupes musicaux | Création, consultation, modification et suppression avec confirmation |
| Annonces | Création, consultation, modification et suppression avec confirmation |
| Relations | Navigation entre groupes et annonces ; conservation des annonces lors de la suppression d’un groupe |
| Administration | Gestion des deux modèles avec authentification et permissions Django |
| Contact | Validation du formulaire et simulation d’envoi d’e-mail dans la console |

Les huit opérations CRUD de l’interface personnalisée ont été vérifiées
manuellement. Le formulaire de contact ne crée aucun objet métier.

## Stack technique

- Python 3.12 et Django 5.2 LTS (5.2.20 dans les environnements vérifiés).
- SQLite locale, ORM Django, templates HTML et CSS ; rendu côté serveur.
- `python-dotenv`, Git et Visual Studio Code.
- Dépendances définies dans [`requirements.txt`](requirements.txt).

## Démarrage rapide

Depuis un terminal Bash, avec Python 3.12 disponible :

```bash
git clone https://github.com/NaoDevWeb31/openclassrooms-python-django.git
cd openclassrooms-python-django
```

Windows (Git Bash) :

```bash
py -3.12 -m venv .venv
source .venv/Scripts/activate
```

macOS :

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

Une alternative uv validée sur macOS ARM64 est décrite dans le
[guide d’installation](docs/installation.md).

```bash
python -m pip install -r requirements.txt
if [ ! -e .env ] && [ ! -L .env ]; then cp .env.example .env; fi
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Sur une installation neuve, reporter la clé générée dans `DJANGO_SECRET_KEY` du
fichier `.env` sans la publier. Ne pas écraser une configuration locale
existante.

Depuis la racine du repository :

```bash
python merchex/manage.py migrate
python merchex/manage.py runserver
```

Ouvrir [Groupes](http://127.0.0.1:8000/bands/) ou
[Annonces](http://127.0.0.1:8000/listings/). Le guide d’installation décrit
également la création des données de démonstration et d’un superutilisateur.

## Architecture du projet

- [`merchex/merchex/`](merchex/merchex/) : configuration et routage du projet.
- [`merchex/listings/`](merchex/listings/) : modèles, formulaires, vues,
  migrations, administration, templates et CSS.
- [`merchex/manage.py`](merchex/manage.py) : commandes Django.

Les annonces référencent facultativement un groupe en base de données. Le détail
des modèles et des relations figure dans la documentation d’architecture.

## Qualité du code et accessibilité

Configuration versionnée de Black, Flake8 et VS Code. Des contrôles ciblés du
DOM et des règles Axe `list` et `listitem` ont été effectués sur quatre pages.
Ils ne constituent pas un audit exhaustif d’accessibilité.

## Vérifications essentielles

Avec l’environnement virtuel activé, depuis la racine :

```bash
python -m pip check
python merchex/manage.py check
python merchex/manage.py makemigrations --check --dry-run
python merchex/manage.py migrate --plan
```

Voir [les tests et vérifications](docs/testing.md) pour les résultats, leur
périmètre et les limites. Les travaux pratiques et contrôles manuels ne
constituent pas une mesure de couverture automatisée.

## Documentation

- [Installation et environnement](docs/installation.md)
- [Architecture](docs/architecture.md)
- [Fonctionnalités CRUD](docs/crud.md)
- [Tests et vérifications](docs/testing.md)
- [Notes pédagogiques](docs/learning-notes.md)
- [Dépannage](docs/troubleshooting.md)

## Parcours de formation

- [x] Partie 1 — Plan de cours
- [x] Partie 2 — Fondamentaux de Django et architecture MVT
- [x] Partie 3 — Administration et gestion des données
- [x] Partie 4 — Développement d’une interface CRUD

## Limites du projet

Application pédagogique locale, non déployée en production. Pas de service SMTP
réel ni de contrôles d’accès spécifiques aux vues CRUD ; CSRF ne remplace pas
l’autorisation. Les messages flash n’ont pas été implémentés. Les tests
documentés ne démontrent ni une couverture automatisée exhaustive ni une
conformité générale d’accessibilité ou de sécurité.

## Ressources officielles

- [Cours OpenClassrooms — Débutez avec le framework Django](https://openclassrooms.com/fr/courses/7172076-debutez-avec-le-framework-django)
- [Repository pédagogique OpenClassrooms](https://github.com/OpenClassrooms-Student-Center/7172076-Debutez-avec-Django)
- [Documentation Django 5.2](https://docs.djangoproject.com/fr/5.2/)
- [Documentation Python 3.12](https://docs.python.org/fr/3.12/)
