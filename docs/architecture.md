# Architecture de Merch Exchange

[Retour au README principal](../README.md)

## Architecture MVT

Django sépare les modèles (données), les vues (traitement des requêtes) et les
templates (présentation). Les vues interrogent l’ORM puis utilisent
`render(request, template, context)` pour générer le HTML côté serveur. Les
redirections sont utilisées après certaines actions réussies. Le CSR et
l’architecture frontend/API REST ont été étudiés, mais ne sont pas implémentés.

## Organisation du projet

Arborescence synthétique après le commit fonctionnel P4C5 (fichiers versionnés) :

```text
openclassrooms-python-django/
├── .env.example
├── .flake8
├── .gitignore
├── .vscode/
│   ├── extensions.json
│   └── settings.json
├── README.md
├── pyproject.toml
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
        ├── forms.py
        ├── models.py
        ├── tests.py
        ├── views.py
        ├── migrations/ (0001–0009 et __init__.py)
        ├── static/listings/styles.css
        └── templates/listings/ (14 fichiers HTML)
```

La documentation complète cette arborescence avec les six fichiers du dossier
`docs/`. Le répertoire extérieur `merchex/` contient `manage.py`, le projet de
configuration `merchex/merchex/` et l’application métier `listings/`.

### Configuration Django

Dans [`settings.py`](../merchex/merchex/settings.py),
`load_dotenv(BASE_DIR.parent / ".env", interpolate=False)` charge la
configuration locale. La clé secrète provient de `DJANGO_SECRET_KEY`, la base
SQLite de `BASE_DIR / "db.sqlite3"`. Le backend de messagerie console est
présenté plus loin. La configuration vérifiée est celle du développement local,
non de production.

## Modèles de données

Source : [`models.py`](../merchex/listings/models.py).

### Band

Représente un groupe musical ; table `listings_band`.

| Champ | Type | Configuration |
| --- | --- | --- |
| `name` | CharField | 100 caractères |
| `genre` | CharField | 5 caractères, `Genre.choices` |
| `biography` | CharField | 1000 caractères |
| `year_formed` | IntegerField | MinValueValidator(1900), MaxValueValidator(2021) |
| `active` | BooleanField | `default=True` |
| `official_homepage` | URLField | `null=True`, `blank=True` |

Énumération `models.TextChoices` :

| Membre | Valeur stockée |
| --- | --- |
| `HIP_HOP` | HH |
| `SYNTH_POP` | SP |
| `ALTERNATIVE_ROCK` | AR |

### Listing

Représente une annonce de vente d’objet musical ; table `listings_listing`.

| Champ | Type | Configuration |
| --- | --- | --- |
| `title` | CharField | 100 caractères |
| `description` | CharField | 1000 caractères, `default=''` |
| `sold` | BooleanField | `default=False` |
| `year` | IntegerField | 1900 à 2021, `null=True`, `blank=True` |
| `type` | CharField | 5 caractères, `Types.choices` |
| `band` | ForeignKey | Band, `null=True`, `on_delete=models.SET_NULL` |

| Membre | Valeur stockée | Libellé |
| --- | --- | --- |
| `RECORDS` | REC | Records |
| `CLOTHING` | CLOT | Clothing |
| `POSTERS` | POST | Posters |
| `MISCELLANEOUS` | MISC | Miscellaneous |

Chaque modèle possède une clé primaire `id` générée par Django. Les choix
définissent les valeurs proposées et leurs libellés ; aucune traduction
supplémentaire des choix n’a été implémentée.

### Champs et validateurs

`max_length`, `TextChoices`, `choices`, valeurs par défaut et validateurs
numériques décrivent la structure et les règles de validation. `null` concerne
le stockage NULL en base ; `blank` concerne la validation des valeurs vides. Les
validateurs Django et les choix ne constituent pas automatiquement des
contraintes SQL. `Model.save()` n’appelle pas automatiquement `full_clean()`.

### Relations entre les modèles

Une relation un-à-plusieurs : un groupe peut avoir zéro à plusieurs annonces,
une annonce référence zéro ou un groupe. La clé étrangère est définie dans
Listing :

```python
band = models.ForeignKey(Band, null=True, on_delete=models.SET_NULL)
```

`listing.band` donne une instance de Band ou `None` ; `listing.band_id` donne
son identifiant ou `None`. La colonne SQL `listings_listing.band_id` référence
`listings_band.id` lorsqu’elle n’est pas nulle.

| Stratégie | Comportement |
| --- | --- |
| CASCADE | Suppression du groupe et de ses annonces |
| PROTECT | Refus de la suppression si des annonces le référencent |
| SET_NULL | Suppression du groupe, conservation des annonces avec référence NULL |

SET_NULL est implémenté et vérifié expérimentalement ; CASCADE et PROTECT ont
été étudiés théoriquement. `on_delete` décrit un comportement Django et non
directement une clause SQL ON DELETE. SET_NULL nécessite une clé étrangère
nullable.

Le champ `band` conserve `blank=False` : il peut être NULL en base mais la
sélection reste obligatoire dans les formulaires d’administration et
ListingForm.

Relation directe : `listing.band`. Relation inverse : en l’absence de
`related_name`, Django fournit un gestionnaire nommé d’après le modèle source
suivi de `_set`. `band.listing_set.all()` équivaut à
`Listing.objects.filter(band=band)`. Voir les
[notes ORM](learning-notes.md#orm-et-validation) pour le filtrage étudié.

Dans les templates, les méthodes sans argument utilisables peuvent être appelées
implicitement. Une annonce sans groupe est traitée avec une condition `if/else` ;
la collection d’un groupe sans annonce avec `for/empty`. Ces ressources
restent valides (GET 200). Voir [CRUD](crud.md#relations-et-intégrité) pour la
navigation.

## Persistance des données

L’ORM permet `objects.create()`, `save()`, `objects.count()`, `objects.all()`,
`objects.get()`, `objects.filter()` et `exists()`. Les relations directes et
inverses permettent de parcourir les données liées. `all()` et `filter()`
peuvent retourner un QuerySet vide ; `get()` sans résultat déclenche
`DoesNotExist`. Les données sont stockées dans la base SQLite locale.

### Migrations

Les fichiers versionnés dans [`migrations/`](../merchex/listings/migrations/)
permettent de reproduire le schéma.

| Fichier | Rôle |
| --- | --- |
| `0001_initial.py` | Création Band |
| `0002_listing.py` | Création Listing |
| `0003_band_active_band_biography_band_genre_and_more.py` | Cinq champs ajoutés à Band |
| `0004_listing_description_listing_sold_listing_type_and_more.py` | Quatre champs ajoutés à Listing |
| `0005_listing_band.py` | ForeignKey nullable vers Band |
| `0006_band_like_new.py` | Ajout expérimental de like_new |
| `0007_remove_band_like_new.py` | Retrait correctif de like_new |
| `0008_listing_good_state.py` | Ajout expérimental de good_state |
| `0009_remove_listing_good_state.py` | Retrait correctif de good_state |

Les valeurs ponctuelles fournies lors des migrations 0003/0004 initialisent les
champs non nullables des enregistrements existants ; contrairement aux valeurs
par défaut du modèle, elles ne sont pas automatiquement réutilisées pour de
nouvelles instances. La migration 0005 conserve les annonces sans attribuer de
groupe.

Les neuf migrations de listings sont appliquées. Les champs expérimentaux ont
disparu ; les définitions finales correspondent à celles obtenues après 0005.
Les évolutions Read, Contact, Create, Update et Delete n’ont pas nécessité de
nouvelle migration pour les fonctionnalités concernées. Voir
[Notes pédagogiques](learning-notes.md#stratégies-de-migrations) pour
l’historique et [Tests](testing.md) pour les preuves.

## Formulaires

Source : [`forms.py`](../merchex/listings/forms.py).

### ContactUsForm

Hérite de `forms.Form` et ne correspond pas à un modèle.

| Champ | Type | Obligatoire | Contrainte |
| --- | --- | --- | --- |
| name | CharField | Non | `required=False` |
| email | EmailField | Oui | Format électronique valide, sans garantie d’existence |
| message | CharField | Oui | 1000 caractères maximum |

### BandForm et ListingForm

Héritent de `forms.ModelForm`. La classe Meta associe le formulaire au modèle ;
`fields = '__all__'` inclut les champs éditables, `exclude` retire les champs
listés.

| Formulaire | Champs exposés | Exclus et valeurs initiales |
| --- | --- | --- |
| BandForm | name, genre, biography, year_formed | active=True, official_homepage=None |
| ListingForm | title, description, year, type, band | sold=False |

Description est obligatoire, year est facultatif et band est un ModelChoiceField
obligatoire. Les champs exclus n’apparaissent pas dans `cleaned_data` ;
l’exclusion ne modifie ni les modèles ni les migrations. Le rendu HTML et les
cycles Create/Update sont détaillés dans [CRUD](crud.md).

## Vues et routage

Les fonctions sont définies dans [`views.py`](../merchex/listings/views.py),
les chemins et noms de routes dans [`urls.py`](../merchex/merchex/urls.py). Les
treize vues applicatives (onze avant P4C5, deux Delete ajoutées) produisent du
HTML via leur template lorsqu’un affichage est nécessaire. Le tableau de
correspondance des routes et les comportements HTTP figurent dans
[CRUD](crud.md).

## Templates et fichiers statiques

Les quatorze fichiers HTML versionnés comprennent treize templates de page et le
gabarit `base.html`, dans
[`templates/listings/`](../merchex/listings/templates/listings/). Les treize
templates de page héritent de ce gabarit.

### Héritage et navigation

`extends`, `block` et `endblock` mutualisent le HTML (DRY), le titre du
navigateur, la feuille CSS et le menu Groupes, Annonces, Contact, À propos. La
confirmation de contact hérite du menu mais ne possède pas de lien dédié. Les
liens reposent sur la résolution inverse via `url`.

### Langage de templates

Interpolation, contexte, boucles `for`, conditions `if/elif/else`, filtres et
accès aux attributs/relations permettent de présenter les données. `form.as_p`
génère champs, labels et erreurs ; `csrf_token` fournit le jeton des formulaires
POST.

| Expression | Fonction |
| --- | --- |
| `upper`, `length` | Transformation du texte, taille d’une collection (expérimentés dans l’ancienne présentation) |
| `band.get_genre_display`, `listing.get_type_display` | Méthode générique `get_FOO_display()` : libellé du choix stocké |
| `band.active\|yesno:"Oui,Non"` | Affichage booléen |
| `listing.sold\|yesno:"Vendu,À vendre"` | Statut de vente |
| `band.official_homepage\|default:"Non renseigné"` | Remplacement d’une valeur fausse, pas seulement NULL |
| `default` sur description | « Non renseigné » si valeur fausse |
| `default` sur type affiché et year | « Non renseignée » si valeur fausse |
| `if/else`, `for/empty` | Gestion des associations et collections absentes |

### CSS

[`styles.css`](../merchex/listings/static/listings/styles.css) est chargé dans
le gabarit via :

```html
{% load static %}
<link rel="stylesheet" href="{% static 'listings/styles.css' %}" />
```

Le sous-répertoire `listings/` évite des collisions de noms entre applications.
La règle `.errorlist { margin-bottom: -10px; }` ajuste l’espacement des erreurs
du formulaire de contact. Le chargement de la feuille a été vérifié manuellement
(voir [Tests](testing.md)).

## Administration Django

[`admin.py`](../merchex/listings/admin.py) enregistre Band et Listing avec
BandAdmin et ListingAdmin, dérivées de `admin.ModelAdmin`. Les quatre
opérations CRUD sont accessibles via `/admin/` avec authentification et
permissions appropriées.

| Modèle | `__str__()` | `list_display` |
| --- | --- | --- |
| Band | `self.name` | name, year_formed, genre |
| Listing | `self.title` | title, sold, year, type, band |

L’affichage du nom des groupes facilite la sélection ForeignKey ; la colonne
BAND affiche l’association. Le formulaire exige un groupe malgré la référence
nullable en base. Les formulaires appliquent les règles de validation et le
cycle PRG : sauvegarde valide, HTTP 302 puis GET 200. Un formulaire invalide
affiche les erreurs sans enregistrement ; une suppression nécessite
confirmation. Les personnalisations n’ont pas modifié le schéma.

## Formulaire de contact et e-mail

`EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'` simule les
messages dans le terminal : pas de SMTP ni d’identifiants de messagerie.

La vue `contact()` valide ContactUsForm puis appelle `send_mail()` : sujet
de forme `Message from … via MerchEx Contact Us form` (README source), avec le nom ou
`anonyme`, message issu de `cleaned_data`, expéditeur
fourni dans le formulaire, destinataire de démonstration `admin@merchex.xyz`.
Elle retourne `redirect('email-sent')` après l’action. Voir les
[notes pédagogiques](learning-notes.md) pour la syntaxe de la f-string. Un formulaire invalide est réaffiché sans
envoi. Aucun objet métier n’est créé.

La vue `email_sent()` rend `email_sent.html` : confirmation pédagogique, sans
envoi externe. Son GET direct ne prouve pas qu’un message a été généré. Le cycle
HTTP et ses limites sont détaillés dans [CRUD](crud.md), les vérifications dans
[Tests](testing.md).

Limites spécifiques : pas de service de messagerie réel, de gestion explicite
des échecs, d’adresse expéditeur contrôlée avec Reply-To, de protection
complémentaire contre spam/doublons ni de tests automatisés de contact
démontrés. Le message est un champ sur une ligne ; Textarea et amélioration des
erreurs/confirmations accessibles restent des pistes.

## Conventions techniques

La configuration Black/Flake8 et VS Code est versionnée ; voir
[Dépannage](troubleshooting.md#vs-code-et-outils-de-qualité). Les règles de
formatage n’impliquent pas une couverture complète de la qualité ou de
l’accessibilité.

## Ressources complémentaires

- [CRUD](crud.md)
- [Installation](installation.md)
- [Tests et vérifications](testing.md)
- [Notes pédagogiques](learning-notes.md)
