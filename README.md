# Débutez avec le framework Django

Repository personnel regroupant les exercices et travaux pratiques réalisés
dans le cadre du cours **Débutez avec le framework Django** d'OpenClassrooms,
suivi via la plateforme EdFlex.

**Statut :** 🟡 Cours en cours

## Objectifs pédagogiques

- Découvrir le framework Django et son architecture MVT
  (Model – View – Template).
- Configurer un projet et créer des applications Django.
- Définir des modèles et manipuler les données avec l'ORM Django.
- Comprendre et gérer les migrations de base de données.
- Utiliser les vues, les routes et les templates Django.
- Exploiter l'interface d'administration de Django.
- Créer des formulaires et implémenter des opérations CRUD.

## Progression du cours

- [ ] Partie 1 — Plan de cours
- [ ] Partie 2 — Fondamentaux de Django et architecture MVT
- [ ] Partie 3 — Administration et gestion des données
- [ ] Partie 4 — Développement d'une interface CRUD

## Projet pratique — Merch Exchange

Le projet fil rouge du cours consiste à développer progressivement
une application web consacrée aux objets musicaux de collection.

L'application permettra de mettre en pratique les principales
fonctionnalités du framework Django, de la modélisation des données
à la création d'une interface de gestion.

Le projet sera développé au fil des chapitres du cours.

## Environnement technique

| Technologie ou outil | Version             |
| -------------------- | ------------------- |
| Python               | 3.12.7              |
| Django               | 5.2.20 LTS          |
| pip                  | 26.3                |
| Git                  | Gestion de versions |
| Visual Studio Code   | IDE                 |

Le projet utilise un environnement virtuel Python indépendant
et des dépendances dont les versions sont définies dans
le fichier `requirements.txt`.

## Installation

### Récupération du repository

```bash
git clone https://github.com/NaoDevWeb31/openclassrooms-python-django.git
cd openclassrooms-python-django
```

### Création et activation de l'environnement virtuel

Sous Windows avec Git Bash :

```bash
py -3.12 -m venv .venv
source .venv/Scripts/activate
```

Sous macOS :

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

### Installation des dépendances

```bash
python -m pip install -r requirements.txt
```

### Vérification de l'installation

```bash
python --version
python -m django --version
python -m pip check
```

## Organisation du repository

```text
openclassrooms-python-django/
├── .gitignore
├── README.md
└── requirements.txt
```

L'arborescence évoluera au fur et à mesure des exercices
et des intégrations pédagogiques.

L'environnement virtuel `.venv/` et les fichiers locaux générés
par Python ou Django sont exclus du suivi Git.

## Contexte de formation

Ce repository s'inscrit dans un parcours de formation Python
suivi via EdFlex et OpenClassrooms, dans une démarche de développement
et de consolidation des compétences en développement logiciel.

Les réalisations sont intégrées progressivement en suivant
les étapes pédagogiques du cours.

## Sources

- [Cours OpenClassrooms — Débutez avec le framework Django](https://openclassrooms.com/fr/courses/7172076-debutez-avec-le-framework-django)
- [Repository pédagogique OpenClassrooms](https://github.com/OpenClassrooms-Student-Center/7172076-Debutez-avec-Django)
- [Documentation officielle de Django 5.2](https://docs.djangoproject.com/fr/5.2/)
- [Documentation officielle de Python 3.12](https://docs.python.org/fr/3.12/)
