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
- Enrichir les modèles avec des types de champs adaptés,
  des énumérations, des valeurs par défaut et des validateurs.
- Définir et manipuler des relations entre les modèles
  à l'aide de clés étrangères.
- Distinguer la validation des données des contraintes
  d'intégrité de la base de données.
- Comprendre et gérer les migrations de base de données.
- Utiliser les vues, les routes et les templates Django.
- Mutualiser la structure HTML avec l'héritage des templates
  et gérer les fichiers statiques.
- Comprendre les différences entre le rendu côté serveur (SSR)
  et le rendu côté client (CSR).
- Exploiter l'interface d'administration de Django.
- Créer des formulaires et implémenter des opérations CRUD.

## Progression du cours

- [x] Partie 1 — Plan de cours
- [x] Partie 2 — Fondamentaux de Django et architecture MVT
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
| python-dotenv        | 1.2.4               |
| SQLite               | Base de données     |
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

### Configuration des variables d'environnement

La clé secrète Django est externalisée dans un fichier `.env`
afin de ne pas exposer sa valeur dans le code source.

Depuis la racine du repository, créer le fichier `.env`
à partir du modèle fourni :

```bash
cp .env.example .env
```

Générer une clé secrète personnelle :

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Reporter la clé générée dans le fichier `.env` :

```dotenv
DJANGO_SECRET_KEY="votre_cle_secrete_generee"
```

Le fichier `.env` est exclu du suivi Git.
Le fichier `.env.example` est versionné et ne contient aucune
valeur sensible.

## Initialisation et démarrage du projet

Depuis la racine du repository, se placer dans le répertoire
contenant le projet Django, avec l'environnement virtuel activé :

```bash
cd merchex
```

Les commandes suivantes doivent être exécutées depuis ce répertoire,
au même niveau que le fichier `manage.py`.

### Initialisation de la base de données

Appliquer les migrations Django :

```bash
python manage.py migrate
```

Cette commande initialise la base de données SQLite locale
et applique les migrations disponibles.

### Création d'un superutilisateur

Créer un compte administrateur Django :

```bash
python manage.py createsuperuser
```

Cette commande permet de définir un identifiant,
une adresse électronique facultative et un mot de passe.

Le compte créé dispose des permissions nécessaires
pour accéder au site d'administration de Django.

Les comptes utilisateurs sont enregistrés dans
la base de données SQLite locale, qui n'est pas versionnée.

Cette étape est donc à effectuer lors d'une nouvelle
installation si aucun compte administrateur n'existe.

### Création des données de démonstration

La base de données SQLite locale n'est pas versionnée.
Après une nouvelle installation, les tables sont créées par
les migrations, mais les données de démonstration sont absentes.

Les données de démonstration permettent d'illustrer
le fonctionnement des vues dynamiques `/hello/` et `/listings/`.

Les templates Django permettent désormais d'afficher
les collections d'objets indépendamment de leur taille.

Ouvrir le shell Django :

```bash
python manage.py shell
```

Créer les groupes musicaux et les annonces :

```python
from listings.models import Band, Listing

Band.objects.create(
    name='De La Soul',
    genre=Band.Genre.HIP_HOP,
    biography='',
    year_formed=1987,
)

Band.objects.create(
    name='Cut Copy',
    genre=Band.Genre.SYNTH_POP,
    biography='',
    year_formed=2001,
)

Band.objects.create(
    name='Foo Fighters',
    genre=Band.Genre.ALTERNATIVE_ROCK,
    biography='',
    year_formed=1994,
)

Listing.objects.create(
    title='Affiche ORIGINALE de la tournée de De La Soul - Fillmore Auditorium San Francisco novembre 2001',
    type=Listing.Types.POSTERS,
    year=2001,
)

Listing.objects.create(
    title='T-shirt du concert de Cut Copy, tournée Free Your Mind, 2013',
    type=Listing.Types.CLOTHING,
    year=2013,
)

Listing.objects.create(
    title='Foo Fighters - l’affiche promo du single Big Me, fin des années 90',
    type=Listing.Types.POSTERS,
)
```

Quitter le shell Django :

```python
exit()
```

Cette opération est à effectuer uniquement sur une base
ne contenant pas encore ces données de démonstration,
afin d'éviter la création de doublons.

### Vérification de la configuration Django

```bash
python manage.py check
```

### Démarrage du serveur de développement

```bash
python manage.py runserver
```

Le serveur de développement est accessible localement à l'adresse :

http://127.0.0.1:8000/

Les pages disponibles sont présentées dans la section
[Fonctionnalités implémentées](#fonctionnalités-implémentées).

Le serveur peut être arrêté avec `Ctrl+C`.

La configuration actuelle est destinée à un environnement
de développement local et non à un déploiement en production.

## Fonctionnalités implémentées

### Vues et routage des URL

L'application `listings` dispose de vues permettant
de servir du contenu HTML à l'aide de la fonction `render()`
et des templates Django.

Les fonctions de vue sont définies dans `listings/views.py`
et associées aux URL dans le fichier de configuration
`merchex/urls.py` du projet.

| Route          | Vue            | Template            | Description              | Type de contenu |
| -------------- | -------------- | ------------------- | ------------------------ | --------------- |
| `/hello/`      | `hello`        | `hello.html`        | Présentation des groupes | Dynamique       |
| `/about-us/`   | `about`        | `about.html`        | Page de présentation     | Statique        |
| `/listings/`   | `listing_list` | `listing_list.html` | Liste des annonces       | Dynamique       |
| `/contact-us/` | `contact`      | `contact.html`      | Page de contact          | Statique        |

Ces pages sont accessibles depuis le serveur de développement
local à l'adresse `http://127.0.0.1:8000`, suivie de la route
correspondante.

Les quatre vues ont été vérifiées manuellement dans le navigateur.
Chaque requête a retourné un statut HTTP `200 OK`.

### Modèles et migrations

Les modèles métier de l'application `listings` sont définis
dans le fichier `listings/models.py`.

#### Modèle Band

Le modèle `Band` représente un groupe musical.
Il est associé à la table SQLite `listings_band`.

| Champ               | Type de champ  | Configuration                 |
| ------------------- | -------------- | ----------------------------- |
| `name`              | `CharField`    | 100 caractères maximum        |
| `genre`             | `CharField`    | 5 caractères, `Genre.choices` |
| `biography`         | `CharField`    | 1000 caractères maximum       |
| `year_formed`       | `IntegerField` | Validateurs de 1900 à 2021    |
| `active`            | `BooleanField` | `default=True`                |
| `official_homepage` | `URLField`     | `null=True`, `blank=True`     |

Les genres musicaux sont définis à l'aide d'une énumération
`models.TextChoices`.

| Membre             | Valeur |
| ------------------ | ------ |
| `HIP_HOP`          | `HH`   |
| `SYNTH_POP`        | `SP`   |
| `ALTERNATIVE_ROCK` | `AR`   |

#### Modèle Listing

Le modèle `Listing` représente une annonce de vente
d'un objet musical. Il est associé à la table SQLite
`listings_listing`.

| Champ         | Type de champ  | Configuration                                         |
| ------------- | -------------- | ----------------------------------------------------- |
| `title`       | `CharField`    | 100 caractères maximum                                |
| `description` | `CharField`    | 1000 caractères, `default=''`                         |
| `sold`        | `BooleanField` | `default=False`                                       |
| `year`        | `IntegerField` | Validateurs de 1900 à 2021, facultatif                |
| `type`        | `CharField`    | 5 caractères, `Types.choices`                         |
| `band`        | `ForeignKey`   | Relation vers Band, `null=True`, `on_delete=SET_NULL` |

Le champ `year` utilise les paramètres `null=True`
et `blank=True` afin de permettre l'absence d'année
lorsque celle-ci est inconnue.

Les catégories d'annonces sont définies à l'aide
d'une énumération `models.TextChoices`.

| Membre          | Valeur |
| --------------- | ------ |
| `RECORDS`       | `REC`  |
| `CLOTHING`      | `CLOT` |
| `POSTERS`       | `POST` |
| `MISCELLANEOUS` | `MISC` |

Chaque modèle dispose également d'une clé primaire `id`
générée automatiquement par Django.

#### Relations entre les modèles

Une relation un-à-plusieurs (One-to-Many) est définie
entre les modèles `Band` et `Listing`.

Un groupe musical peut être associé à zéro, une ou plusieurs
annonces. Une annonce peut être associée à un seul groupe
musical ou ne posséder aucune association.

La clé étrangère est déclarée dans le modèle `Listing` :

```python
band = models.ForeignKey(
    Band,
    null=True,
    on_delete=models.SET_NULL
)
```

L'ORM Django permet d'accéder au groupe associé à une annonce
à l'aide de deux attributs distincts :

| Attribut          | Valeur retournée                |
| ----------------- | ------------------------------- |
| `listing.band`    | Instance de `Band` ou `None`    |
| `listing.band_id` | Identifiant du groupe ou `None` |

Dans la base de données, la colonne `band_id` de la table
`listings_listing` référence la clé primaire `id` de la table
`listings_band` lorsqu'elle n'est pas nulle.

Le paramètre `on_delete` définit le comportement de Django
lors de la suppression d'un objet référencé.

| Stratégie  | Comportement                                                                 |
| ---------- | ---------------------------------------------------------------------------- |
| `CASCADE`  | Supprime le groupe et les annonces qui lui sont associées                    |
| `PROTECT`  | Empêche la suppression du groupe tant que des annonces le référencent        |
| `SET_NULL` | Supprime le groupe et conserve les annonces en mettant leur référence à NULL |

La stratégie `SET_NULL` est utilisée dans le projet afin de
préserver les annonces lors de la suppression d'un groupe.
Elle nécessite que la clé étrangère autorise les valeurs NULL.

Les stratégies `CASCADE` et `PROTECT` ont été étudiées
théoriquement. Le comportement de `SET_NULL` a été vérifié
expérimentalement dans l'application.

Le comportement de `on_delete` est implémenté par Django
et ne correspond pas directement à une clause SQL `ON DELETE`.

Le champ `band` utilise `null=True`, ce qui autorise l'absence
de référence en base de données. Le paramètre `blank` conserve
sa valeur par défaut `False` : la sélection d'un groupe reste
obligatoire dans le formulaire d'administration.

#### Configuration et validation des champs

Les fonctionnalités suivantes ont été mises en pratique :

- Sélection des types de champs selon les données métier.
- Définition des longueurs maximales avec `max_length`.
- Définition de choix prédéfinis avec `TextChoices` et `choices`.
- Initialisation des champs avec des valeurs par défaut.
- Configuration des champs facultatifs avec `null` et `blank`.
- Validation des bornes numériques avec `MinValueValidator`
  et `MaxValueValidator`.

Le paramètre `null` concerne le stockage des valeurs NULL
dans la base de données, tandis que `blank` concerne
la validation des valeurs vides.

Les validateurs et les choix prédéfinis relèvent de la validation
Django et ne constituent pas automatiquement des contraintes SQL.

La méthode `save()` ne déclenche pas automatiquement
la validation complète du modèle avec `full_clean()`.

#### Gestion des migrations

Les migrations permettent de gérer les évolutions du schéma
de la base de données.

| Migration                                                        | Opération                           |
| ---------------------------------------------------------------- | ----------------------------------- |
| `0001_initial.py`                                                | Création du modèle Band             |
| `0002_listing.py`                                                | Création du modèle Listing          |
| `0003_band_active_band_biography_band_genre_and_more.py`         | Ajout de cinq champs à Band         |
| `0004_listing_description_listing_sold_listing_type_and_more.py` | Ajout de quatre champs à Listing    |
| `0005_listing_band.py`                                           | Ajout d'une clé étrangère vers Band |

Ces cinq migrations ont été générées avec `makemigrations`
et appliquées avec succès à la base de données locale
à l'aide de la commande `migrate`.

Les migrations `0003` et `0004` enrichissent les modèles
existants tout en permettant la conservation des données.

Les valeurs ponctuelles fournies lors de la génération
des migrations permettent d'initialiser les nouveaux champs
non nullables des enregistrements existants.

Contrairement aux valeurs par défaut déclarées dans les modèles,
elles ne sont pas automatiquement réutilisées lors de
l'instanciation de nouveaux objets.

Certaines données existantes ont reçu des valeurs provisoires
lors des migrations. En particulier, le champ `type` des annonces
existantes a été initialisé avec une chaîne vide, qui devra être
remplacée par une catégorie valide dans la suite du cours.

La migration `0005` ajoute le champ `band` au modèle `Listing`.
Le paramètre `null=True` permet de conserver les annonces
existantes sans leur attribuer de groupe lors de la migration.
Les trois annonces historiques possèdent actuellement
une référence `band_id` nulle. Leur association aux groupes
sera réalisée lors d'un enrichissement ultérieur des données.

Les fichiers de migration sont versionnés afin de permettre
la reproduction du schéma de la base de données.

#### Erreurs de validation et de persistance étudiées

Plusieurs exceptions ont été volontairement provoquées dans
le shell Django afin de comprendre le fonctionnement
des migrations, de la validation des modèles et des contraintes
d'intégrité.

| Exception          | Cause observée                                             | Résolution                                                           |
| ------------------ | ---------------------------------------------------------- | -------------------------------------------------------------------- |
| `OperationalError` | Colonne inexistante dans SQLite                            | Génération et application de la migration                            |
| `IntegrityError`   | Contrainte `NOT NULL` non respectée                        | Renseignement du champ obligatoire                                   |
| `ValidationError`  | Référence vers un groupe inexistant lors de `full_clean()` | Détection de la référence invalide avant toute écriture              |
| `IntegrityError`   | Contrainte de clé étrangère non respectée                  | Annulation de la transaction et contrôle de l'absence de persistance |

Une instance temporaire du modèle `Band` a ensuite été
enregistrée avec succès, puis supprimée avec `delete()`.

Une instance temporaire du modèle `Listing` a également été
créée en mémoire avec l'identifiant d'un groupe inexistant.
La méthode `full_clean()` a déclenché une `ValidationError`
sans écriture en base de données.

Une tentative de sauvegarde avec `save()` dans un bloc
`transaction.atomic()` a ensuite déclenché une `IntegrityError`
associée à la contrainte de clé étrangère SQLite :

```text
FOREIGN KEY constraint failed
```

La méthode `save()` n'appelle pas automatiquement `full_clean()`,
mais les contraintes d'intégrité actives de la base de données
restent applicables. Avec SQLite, leur vérification peut être
différée jusqu'à la validation de la transaction.

L'exception a été interceptée à l'extérieur du bloc atomique.
L'annulation de la transaction (rollback) a été confirmée
par une requête `exists()` retournant `False` pour l'annonce
invalide.

### Persistance et affichage dynamique

L'ORM Django permet de manipuler les données de la base SQLite
à partir des modèles Python.

Les opérations suivantes ont été mises en pratique
dans le shell Django :

- Création d'instances de modèles.
- Sauvegarde des objets avec `save()`.
- Création et sauvegarde avec `objects.create()`.
- Comptage des enregistrements avec `objects.count()`.
- Récupération des objets avec `objects.all()`.

La base de données locale contient actuellement trois groupes
musicaux et trois annonces de démonstration.

Les vues `hello()` et `listing_list()` récupèrent les objets
depuis la base de données et les transmettent aux templates
à l'aide d'un dictionnaire de contexte.

Les collections d'objets sont parcourues dynamiquement
dans les templates, sans dépendre d'un nombre fixe
d'enregistrements.

### Administration Django et opérations CRUD

Le site d'administration intégré à Django permet
de gérer les données de l'application depuis
une interface web.

Il est accessible localement à l'adresse :

http://127.0.0.1:8000/admin/

L'accès nécessite une authentification avec un compte
disposant des permissions appropriées.

#### Enregistrement des modèles

Les modèles `Band` et `Listing` sont enregistrés
dans le site d'administration à partir du fichier
`listings/admin.py`.

Les quatre opérations CRUD ont été mises en pratique
sur chacun des deux modèles.

| Opération | Signification | Action dans l'administration  |
| --------- | ------------- | ----------------------------- |
| Create    | Création      | Ajouter un enregistrement     |
| Read      | Lecture       | Consulter les enregistrements |
| Update    | Modification  | Modifier un enregistrement    |
| Delete    | Suppression   | Supprimer un enregistrement   |

Les formulaires générés par Django permettent
de saisir et de valider les données avant
leur enregistrement dans la base de données.

#### Personnalisation de la représentation des objets

La méthode spéciale `__str__` est définie dans chacun
des modèles afin de fournir une représentation
textuelle explicite des instances.

| Modèle    | Valeur retournée |
| --------- | ---------------- |
| `Band`    | `self.name`      |
| `Listing` | `self.title`     |

Cette personnalisation améliore la lisibilité
des objets dans l'interface d'administration.

#### Personnalisation de l'interface d'administration

Les classes `BandAdmin` et `ListingAdmin` héritent
de `admin.ModelAdmin`.

L'attribut `list_display` permet de définir les champs
affichés dans les listes d'enregistrements.

| Classe         | Colonnes affichées                      |
| -------------- | --------------------------------------- |
| `BandAdmin`    | `name`, `year_formed`, `genre`          |
| `ListingAdmin` | `title`, `sold`, `year`, `type`, `band` |

Chaque modèle est associé à sa classe d'administration :

```python
admin.site.register(Band, BandAdmin)
admin.site.register(Listing, ListingAdmin)
```

Ces personnalisations ne modifient pas le schéma
de la base de données et ne nécessitent donc
aucune migration supplémentaire.

#### Gestion des relations dans l'administration

La clé étrangère `band` permet à Django de générer
un champ de sélection des groupes musicaux existants
lors de la création ou de la modification d'une annonce.

La représentation textuelle des instances de `Band`,
définie avec `__str__()`, permet d'afficher le nom des groupes
dans le formulaire plutôt que leur seul identifiant.

Le champ `band` a été ajouté à l'attribut `list_display`
de la classe `ListingAdmin` afin d'afficher le groupe associé
dans la colonne BAND de la liste des annonces.

Les annonces historiques sans groupe associé sont conservées.
Bien que leur référence soit nulle en base de données,
le formulaire d'administration exige la sélection d'un groupe.

Lors de la suppression d'un groupe, la stratégie `SET_NULL`
permet de conserver les annonces associées et de mettre
leur clé étrangère à NULL. Ce comportement a été vérifié
depuis l'administration et confirmé à l'aide de l'ORM Django.

#### Validation des formulaires et cycle HTTP

Les formulaires d'administration prennent en compte
les règles de validation définies dans les modèles,
notamment les champs obligatoires, les choix prédéfinis
et les validateurs.

Lorsqu'un formulaire valide est enregistré,
Django applique le cycle Post/Redirect/Get (PRG) :

- Transmission des données avec une requête POST.
- Validation et enregistrement des données.
- Redirection avec une réponse HTTP `302`.
- Affichage de la page cible avec une requête GET
  retournant un statut HTTP `200 OK`.

Lorsqu'un formulaire contient des données invalides,
il est réaffiché avec les erreurs de validation,
sans enregistrement de l'objet.

La suppression des enregistrements nécessite
une confirmation avant son exécution.

### Templates Django et architecture MVT

La présentation HTML est désormais séparée de la logique Python,
conformément à l'architecture MVT de Django.

Les templates de l'application sont regroupés dans le répertoire
`listings/templates/listings/`.

Les quatre vues utilisent la fonction `render()` pour générer
une réponse HTTP à partir de leur template respectif.

Les fonctionnalités suivantes du langage de templates Django
ont été mises en pratique :

- Interpolation des variables.
- Transmission des données via un dictionnaire de contexte.
- Parcours des collections avec les boucles `for`.
- Transformation des valeurs affichées avec les filtres
  `upper` et `length`.
- Affichage conditionnel avec les instructions `if`,
  `elif` et `else`.

La page de présentation des groupes musicaux affiche
dynamiquement les noms des groupes en majuscules,
leur nombre et un message adapté à la taille de la collection.

La page des annonces affiche dynamiquement les titres
des objets enregistrés en base de données.

Les pages À propos et Contact utilisent des templates
dont le contenu est statique.

Cette séparation des responsabilités améliore la lisibilité
et la maintenabilité du code.

### Héritage des templates et mutualisation du HTML

La structure HTML commune aux différentes pages est centralisée
dans un gabarit de base `base.html`, conformément au principe
DRY (Don't Repeat Yourself).

Les quatre templates de page héritent de ce gabarit
et définissent leur contenu spécifique.

Les fonctionnalités suivantes du langage de templates Django
ont été mises en pratique :

- Héritage d'un gabarit avec la balise `extends`.
- Définition des blocs personnalisables avec `block`
  et `endblock`.
- Mutualisation de la structure HTML commune.
- Centralisation du titre de l'onglet du navigateur
  et du chargement de la feuille de style.

Cette organisation réduit la duplication du code HTML
et facilite la maintenance des éléments communs aux pages.

### Gestion des fichiers statiques

Les fichiers statiques de l'application sont regroupés
dans le répertoire `listings/static/listings/`.

Le fichier `styles.css` est référencé dans le gabarit
de base à l'aide des balises `load static` et `static`
du langage de templates Django.

```html
{% load static %}
<link rel="stylesheet" href="{% static 'listings/styles.css' %}" />
```

L'utilisation d'un sous-répertoire portant le nom
de l'application permet d'éviter les conflits de noms
entre les fichiers statiques de différentes applications.

Le chargement de la feuille de style a été vérifié
manuellement dans le navigateur à l'aide d'une règle CSS
temporaire.

Cette règle a ensuite été supprimée.
Le fichier `styles.css` est actuellement vide et reste
disponible pour les prochaines évolutions graphiques
de l'application.

### Rendu côté serveur et côté client

L'application utilise actuellement le rendu côté serveur
(SSR — Server-Side Rendering).

Django récupère les données nécessaires, les transmet
aux templates et génère le contenu HTML avant de l'envoyer
au navigateur.

Le rendu côté client (CSR — Client-Side Rendering)
a également été abordé théoriquement, notamment dans
le cadre d'une architecture séparant une API REST
et une application frontend JavaScript.

Cette seconde architecture n'est pas implémentée
dans le projet actuel.

### Vérifications fonctionnelles et non-régression

Après la mise en place de l'héritage des templates
et du chargement des fichiers statiques, les quatre pages
de l'application ont été vérifiées manuellement.

| Route          | Statut HTTP | Résultat |
| -------------- | ----------- | -------- |
| `/hello/`      | `200 OK`    | Conforme |
| `/about-us/`   | `200 OK`    | Conforme |
| `/listings/`   | `200 OK`    | Conforme |
| `/contact-us/` | `200 OK`    | Conforme |

Les vérifications ont notamment porté sur :

- La conservation du contenu spécifique de chaque page.
- L'affichage dynamique des groupes musicaux et des annonces.
- Le fonctionnement des boucles, des filtres et de l'affichage
  conditionnel pour les données de démonstration.
- L'héritage du gabarit de base.
- Le chargement de la feuille de style.
- La suppression effective du style temporaire.

Les réponses HTTP `200 OK` et `304 Not Modified`
ont confirmé le chargement de la ressource statique
et le fonctionnement du cache du navigateur.

Aucune régression n'a été constatée sur le périmètre testé.

Une nouvelle campagne de tests de non-régression a été
réalisée après l'enrichissement des modèles
et l'application des migrations `0003` et `0004`.

| Route          | Statut HTTP | Taille de la réponse | Résultat |
| -------------- | ----------- | -------------------- | -------- |
| `/hello/`      | `200 OK`    | 537 octets           | Conforme |
| `/about-us/`   | `200 OK`    | 230 octets           | Conforme |
| `/listings/`   | `200 OK`    | 579 octets           | Conforme |
| `/contact-us/` | `200 OK`    | 252 octets           | Conforme |

Les quatre pages ont été vérifiées manuellement dans
le navigateur et leurs tailles de réponse HTTP sont
restées identiques à celles de la campagne précédente.

Le chargement de la feuille de style a également été
confirmé par une réponse HTTP `200 OK`.

Les quatre tests de non-régression ont été validés.
Aucune régression visuelle ou fonctionnelle n'a été
constatée sur les pages testées.

Les opérations CRUD ont également été vérifiées
manuellement depuis le site d'administration de Django.

| Modèle    | Create | Read   | Update | Delete |
| --------- | ------ | ------ | ------ | ------ |
| `Band`    | Validé | Validé | Validé | Validé |
| `Listing` | Validé | Validé | Validé | Validé |

Les vérifications ont notamment porté sur :

- L'authentification avec un superutilisateur.
- La validation des champs obligatoires.
- La personnalisation de la représentation des objets.
- L'affichage des colonnes configurées avec `list_display`.
- La modification des enregistrements.
- La confirmation de suppression individuelle et groupée.

Les enregistrements temporaires créés durant ces tests
ont été supprimés afin de conserver les trois groupes
musicaux et les trois annonces de démonstration.

Une nouvelle campagne de tests de non-régression
a été réalisée après la personnalisation des modèles
et du site d'administration de Django.

| Route          | Statut HTTP | Taille de la réponse | Résultat |
| -------------- | ----------- | -------------------- | -------- |
| `/hello/`      | `200 OK`    | 537 octets           | Conforme |
| `/about-us/`   | `200 OK`    | 230 octets           | Conforme |
| `/listings/`   | `200 OK`    | 579 octets           | Conforme |
| `/contact-us/` | `200 OK`    | 252 octets           | Conforme |

Les tailles des réponses HTTP sont restées identiques
à celles de la campagne précédente.

Le chargement de la feuille de style a également été
confirmé par une réponse HTTP `304 Not Modified`.

Les quatre tests de non-régression ont été validés.
Aucune régression visuelle ou fonctionnelle n'a été
constatée sur les pages testées.

#### Vérification des relations entre les modèles

Après l'ajout de la clé étrangère `band` et l'application
de la migration `0005`, des vérifications fonctionnelles
ont été réalisées depuis le site d'administration
et le shell Django.

| Vérification                    | Résultat observé                                               |
| ------------------------------- | -------------------------------------------------------------- |
| Création d'un groupe temporaire | Conforme — Groupe enregistré                                   |
| Création d'une annonce associée | Conforme — Relation enregistrée                                |
| Suppression avec `SET_NULL`     | Conforme — Annonce conservée, référence mise à NULL            |
| Validation avec `full_clean()`  | Conforme — `ValidationError` pour une référence inexistante    |
| Contrainte SQL et rollback      | Conforme — `IntegrityError`, aucune annonce invalide persistée |

La sélection d'un groupe dans le formulaire d'administration
et son affichage dans la colonne BAND ont également été vérifiés.

Les données temporaires ont été supprimées de manière ciblée.
Les trois groupes musicaux et les trois annonces historiques
ont été conservés. Une vérification avec l'ORM Django a confirmé
l'absence de données temporaires restantes et de références
orphelines sur le périmètre contrôlé.

Une nouvelle campagne de tests de non-régression a été
réalisée après ces opérations.

| Route          | Statut HTTP | Taille de la réponse | Résultat |
| -------------- | ----------- | -------------------- | -------- |
| `/hello/`      | `200 OK`    | 537 octets           | Conforme |
| `/about-us/`   | `200 OK`    | 230 octets           | Conforme |
| `/listings/`   | `200 OK`    | 579 octets           | Conforme |
| `/contact-us/` | `200 OK`    | 252 octets           | Conforme |

Les quatre pages ont été vérifiées manuellement dans
le navigateur. Leurs tailles de réponse HTTP sont restées
identiques à celles de la campagne précédente.

Le chargement de la feuille de style a également été
confirmé par une réponse HTTP `304 Not Modified`.

Les cinq scénarios pratiques et les quatre tests de
non-régression ont été validés. Aucune régression visuelle
ou fonctionnelle n'a été constatée sur le périmètre testé.

## Organisation du repository

```text
openclassrooms-python-django/
├── .env.example
├── .gitignore
├── README.md
├── requirements.txt
└── merchex/
    ├── manage.py
    ├── merchex/
    │   ├── __init__.py
    │   ├── asgi.py
    │   ├── settings.py
    │   ├── urls.py
    │   └── wsgi.py
    └── listings/
        ├── __init__.py
        ├── admin.py
        ├── apps.py
        ├── migrations/
        │   ├── __init__.py
        │   ├── 0001_initial.py
        │   ├── 0002_listing.py
        │   ├── 0003_band_active_band_biography_band_genre_and_more.py
        │   ├── 0004_listing_description_listing_sold_listing_type_and_more.py
        │   └── 0005_listing_band.py
        ├── models.py
        ├── static/
        │   └── listings/
        │       └── styles.css
        ├── templates/
        │   └── listings/
        │       ├── about.html
        │       ├── base.html
        │       ├── contact.html
        │       ├── hello.html
        │       └── listing_list.html
        ├── tests.py
        └── views.py
```

Le répertoire extérieur `merchex/` contient le projet Django,
l'utilitaire de ligne de commande `manage.py` et ses applications.

Le répertoire de projet `merchex/merchex/` centralise
la configuration globale du projet.

Le répertoire d'application `merchex/listings/` regroupe
les composants propres à l'application `listings`.

L'arborescence évoluera au fur et à mesure des exercices
et des intégrations pédagogiques.

L'environnement virtuel `.venv/`, le fichier `.env`,
la base de données locale `db.sqlite3` et les fichiers locaux générés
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
