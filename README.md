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
- Annuler des migrations et générer des migrations correctives
  tout en préservant la cohérence de l'historique.
- Identifier, analyser et résoudre des conflits de migrations
  dans un contexte de développement collaboratif.
- Utiliser les vues, les routes et les templates Django.
- Mutualiser la structure HTML avec l'héritage des templates
  et gérer les fichiers statiques.
- Comprendre les différences entre le rendu côté serveur (SSR)
  et le rendu côté client (CSR).
- Exploiter l'interface d'administration de Django.
- Implémenter des vues en liste et des vues détaillées
  permettant de consulter les données des modèles.
- Configurer des routes dynamiques et nommées,
  et générer les URL à l'aide de la résolution inverse.
- Gérer les ressources inexistantes et les réponses HTTP associées.
- Exploiter les relations directes et inverses entre les modèles
  dans les vues et les templates.
- Définir des formulaires Django, traiter les requêtes GET et POST
  et valider les données côté serveur.
- Distinguer les données brutes des données nettoyées,
  les formulaires liés des formulaires non liés et les erreurs
  de validation des erreurs HTTP.
- Exécuter une action métier à partir de données validées
  et appliquer le cycle Post/Redirect/Get.
- Comprendre le rôle de la protection CSRF dans les formulaires.
- Générer des formulaires à partir des modèles avec ModelForm,
  sélectionner les champs exposés et exploiter leurs valeurs par défaut.
- Créer et persister des objets depuis une interface personnalisée,
  en combinant validation native, validation Django et contraintes SQL.
- Réutiliser les ModelForm pour modifier les instances existantes
  et préserver les champs exclus du formulaire.

- Créer des formulaires et implémenter des opérations CRUD.

## Progression du cours

- [x] Partie 1 — Plan de cours
- [x] Partie 2 — Fondamentaux de Django et architecture MVT
- [x] Partie 3 — Administration et gestion des données
- [ ] Partie 4 — Développement d'une interface CRUD

## Projet pratique — Merch Exchange

Le projet fil rouge du cours consiste à développer progressivement
une application web consacrée aux objets musicaux de collection.

L'application permet de mettre en pratique les principales
fonctionnalités du framework Django, de la modélisation des données
à la création d'une interface de gestion.

Elle dispose actuellement d'une interface d'administration
permettant de gérer les groupes musicaux et les annonces,
ainsi que d'une interface de consultation personnalisée
permettant d'afficher les listes et les détails de ces objets.

Les opérations Create, Read et Update de l'interface CRUD personnalisée
sont désormais implémentées pour les groupes et les annonces.

L'application dispose également d'un formulaire de contact
personnalisé permettant de récupérer et valider les données
saisies, de simuler l'envoi d'un e-mail et de rediriger
l'utilisateur vers une page de confirmation.

Ce formulaire ne crée pas d'objet de modèle et n'effectue
aucune écriture métier dans la base de données.

Le projet sera développé au fil des chapitres du cours.

## Environnement technique

| Technologie ou outil | Version                           |
| -------------------- | --------------------------------- |
| Python               | 3.12.7 (Windows), 3.12.16 (macOS) |
| Django               | 5.2.20 LTS                        |
| pip                  | 26.3 (Windows), 26.3.1 (macOS)    |
| python-dotenv        | 1.2.4                             |
| SQLite               | Base de données                   |
| Git                  | Gestion de versions               |
| Visual Studio Code   | IDE                               |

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

Alternative validée sous macOS ARM64, avec uv déjà installé :

```bash
"$HOME/.local/bin/uv" venv --python 3.12 --seed .venv
source .venv/bin/activate
```

Cette méthode permet d'utiliser Python 3.12 dans le projet sans modifier
le Python global. Voir [installation de uv](https://docs.astral.sh/uv/getting-started/installation/).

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
le fonctionnement des vues dynamiques `/bands/` et `/listings/`,
ainsi que des pages détaillées accessibles depuis ces listes.

Les templates Django permettent désormais d'afficher
les collections d'objets indépendamment de leur taille
et de consulter les informations d'un objet précis.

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

Les annonces sont initialement créées sans groupe associé.
Cette configuration permet également de vérifier
la gestion des relations absentes dans les vues détaillées.

Des associations peuvent ensuite être définies
à l'aide de l'ORM Django ou du site d'administration,
sous réserve de respecter les règles de validation des modèles.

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

Les principales pages de consultation sont accessibles
aux adresses suivantes :

- Groupes : http://127.0.0.1:8000/bands/
- Annonces : http://127.0.0.1:8000/listings/
- À propos : http://127.0.0.1:8000/about-us/
- Contact : http://127.0.0.1:8000/contact-us/
- Confirmation de contact : http://127.0.0.1:8000/email-sent/
- Création d'un groupe : http://127.0.0.1:8000/bands/add/
- Création d'une annonce : http://127.0.0.1:8000/listings/add/
- Administration : http://127.0.0.1:8000/admin/

Les pages détaillées sont accessibles depuis les liens
présents dans les listes des groupes et des annonces.
Les formulaires de modification sont accessibles depuis les listes et les détails.

La page de confirmation est normalement atteinte après
une soumission valide du formulaire de contact. Elle reste
également accessible directement par une requête GET.
Son affichage seul ne prouve pas qu'un message a été envoyé.

Les routes disponibles sont présentées dans la section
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

| Route                        | Vue              | Nom de route     | Template              | Description                | Type de contenu |
| ---------------------------- | ---------------- | ---------------- | --------------------- | -------------------------- | --------------- |
| `/bands/`                    | `band_list`      | `band-list`      | `band_list.html`      | Liste des groupes          | Dynamique       |
| `/bands/<int:id>/`           | `band_detail`    | `band-detail`    | `band_detail.html`    | Détail d'un groupe         | Dynamique       |
| `/listings/`                 | `listing_list`   | `listing-list`   | `listing_list.html`   | Liste des annonces         | Dynamique       |
| `/listings/<int:id>/`        | `listing_detail` | `listing-detail` | `listing_detail.html` | Détail d'une annonce       | Dynamique       |
| `/about-us/`                 | `about`          | `about`          | `about.html`          | Page de présentation       | Statique        |
| `/contact-us/`               | `contact`        | `contact`        | `contact.html`        | Formulaire de contact      | Dynamique       |
| `/email-sent/`               | `email_sent`     | `email-sent`     | `email_sent.html`     | Confirmation de contact    | Statique        |
| `/bands/add/`                | `band_create`    | `band-create`    | `band_create.html`    | Création d'un groupe       | Dynamique       |
| `/listings/add/`             | `listing_create` | `listing-create` | `listing_create.html` | Création d'une annonce     | Dynamique       |
| `/bands/<int:id>/change/`    | `band_update`    | `band-update`    | `band_update.html`    | Modification d'un groupe   | Dynamique       |
| `/listings/<int:id>/change/` | `listing_update` | `listing-update` | `listing_update.html` | Modification d'une annonce | Dynamique       |

Ces pages sont accessibles depuis le serveur de développement
local à l'adresse `http://127.0.0.1:8000`, suivie de la route
correspondante.

Les onze vues applicatives ont été vérifiées manuellement
au cours des campagnes de tests du projet.
Les requêtes GET nominales ont retourné HTTP `200 OK`.
La vue `contact()` traite également les requêtes POST :
elle retourne HTTP `200 OK` si les données sont invalides
et HTTP `302` après une soumission valide et un envoi simulé.
Les vues de création traitent également les POST et redirigent
vers le détail de l'objet après une sauvegarde réussie.
Les vues de modification appliquent également ce cycle à une instance existante.

L'ancienne route `/hello/`, initialement utilisée
pour présenter les groupes musicaux, a été volontairement
remplacée par `/bands/`.

Le template `hello.html` a également été remplacé
par `band_list.html` afin de refléter le rôle
de la nouvelle vue en liste.

#### État d'avancement de l'interface CRUD

Une interface CRUD permet de réaliser les quatre opérations
fondamentales de gestion des données.

| Opération | Signification | Administration Django | Interface personnalisée |
| --------- | ------------- | --------------------- | ----------------------- |
| Create    | Création      | Implémentée           | Implémentée             |
| Read      | Lecture       | Implémentée           | Implémentée             |
| Update    | Modification  | Implémentée           | Implémentée             |
| Delete    | Suppression   | Implémentée           | À venir                 |

L'interface personnalisée permet actuellement
de créer, consulter et modifier les groupes et les annonces.

Le formulaire de contact illustre la récupération et la
validation de données sans créer d'objet `Band` ou `Listing`.
Il ne constitue donc pas une implémentation de l'opération
Create de l'interface CRUD personnalisée.

La suppression reste accessible depuis l'administration Django
et sera intégrée à l'interface personnalisée dans la suite du cours.

#### Vues en liste

Une vue en liste récupère une collection d'objets
à partir d'un modèle Django.

La méthode `objects.all()` permet d'obtenir
un QuerySet représentant l'ensemble des objets du modèle.

La vue `band_list()` récupère les groupes musicaux
et transmet cette collection au template :

```python
def band_list(request):
    bands = Band.objects.all()

    return render(
        request,
        'listings/band_list.html',
        {'bands': bands}
    )
```

La vue `listing_list()` repose sur le même principe
pour les objets du modèle `Listing`.

Les templates parcourent les collections avec la balise `for`
et affichent les objets disponibles indépendamment
du nombre d'enregistrements présents dans la base de données.

#### Vues détaillées

Une vue détaillée permet de consulter les informations
d'un objet précis à partir de son identifiant.

La route suivante associe un identifiant dynamique
à la fonction de vue `band_detail()` :

```python
path('bands/<int:id>/', views.band_detail, name='band-detail')
```

Le convertisseur `int` capture un segment composé de chiffres,
le convertit en entier et transmet sa valeur à la vue
sous la forme d'un argument nommé `id`.

La vue utilise ensuite cet identifiant
pour récupérer l'objet correspondant :

```python
def band_detail(request, id):
    band = get_object_or_404(Band, id=id)

    return render(
        request,
        'listings/band_detail.html',
        {'band': band}
    )
```

La vue `listing_detail()` utilise le même mécanisme
pour récupérer une instance du modèle `Listing`.

Les vues détaillées transmettent une instance unique
au template, contrairement aux vues en liste
qui transmettent une collection d'objets.

| Vue                | Récupération ORM                    | Clé du contexte | Type de donnée   |
| ------------------ | ----------------------------------- | --------------- | ---------------- |
| `band_list()`      | `Band.objects.all()`                | `bands`         | QuerySet         |
| `band_detail()`    | `get_object_or_404(Band, id=id)`    | `band`          | Instance Band    |
| `listing_list()`   | `Listing.objects.all()`             | `listings`      | QuerySet         |
| `listing_detail()` | `get_object_or_404(Listing, id=id)` | `listing`       | Instance Listing |

#### Gestion des ressources inexistantes

La méthode `objects.get()` permet de récupérer
une instance correspondant aux critères indiqués.

Lorsqu'aucun objet ne correspond à la recherche,
Django déclenche l'exception `DoesNotExist`
propre au modèle concerné.

Par exemple :

```python
band = Band.objects.get(id=id)
```

Si cette exception n'est pas interceptée dans une vue,
la requête peut produire une réponse HTTP
`500 Internal Server Error`.

Ce comportement a été observé volontairement
lors d'une requête vers un groupe inexistant.

La fonction `get_object_or_404()` permet de gérer
cette situation de manière adaptée à une application web :

```python
from django.shortcuts import get_object_or_404

band = get_object_or_404(Band, id=id)
```

Lorsque l'objet demandé n'existe pas,
cette fonction déclenche une exception `Http404`.

Django traite cette exception et retourne
une réponse HTTP `404 Not Found`.

Une route non reconnue peut également produire
une réponse HTTP `404 Not Found`, mais sans exécuter
la fonction de vue.

| Situation                                | Exception éventuelle | Statut HTTP |
| ---------------------------------------- | -------------------- | ----------- |
| Objet existant                           | Aucune               | `200 OK`    |
| Objet absent avec `get()` non intercepté | `DoesNotExist`       | `500`       |
| Objet absent avec `get_object_or_404()`  | `Http404`            | `404`       |
| Identifiant incompatible avec la route   | `Resolver404`        | `404`       |

Le convertisseur `int` vérifie la forme du paramètre,
mais ne vérifie pas l'existence de l'objet en base de données.

Il est également nécessaire de distinguer
la récupération d'une instance unique de celle
d'une collection.

Les méthodes `all()` et `filter()` peuvent retourner
un QuerySet vide sans déclencher `DoesNotExist`.

Dans une vue en liste ou dans la présentation
d'objets associés, une collection vide peut donc
produire une réponse HTTP `200 OK`.

#### Routes nommées et résolution inverse des URL

Les routes de l'application disposent de noms
définis à l'aide du paramètre `name`.

Par exemple :

```python
path('bands/', views.band_list, name='band-list'),
path('bands/<int:id>/', views.band_detail, name='band-detail'),
path('listings/', views.listing_list, name='listing-list'),
path('listings/<int:id>/', views.listing_detail, name='listing-detail'),
```

Les noms de routes permettent de générer les URL
sans écrire directement leurs chemins dans les templates.

La balise `url` du langage de templates Django
permet d'effectuer cette résolution inverse :

```html
<a href="{% url 'band-detail' band.id %}"> {{ band.name }} </a>
```

Les arguments peuvent être transmis
de manière positionnelle ou nommée :

```html
{% url 'band-detail' band.id %} {% url 'band-detail' id=band.id %}
```

Les deux expressions génèrent le même chemin
lorsque l'identifiant et la configuration de la route
sont identiques.

La fonction Python `reverse()` fournit un mécanisme
équivalent en dehors des templates :

```python
from django.urls import reverse

reverse('band-list')
reverse('band-detail', args=[1])
reverse('listing-detail', kwargs={'id': 2})
```

Les résultats obtenus dans le projet sont :

```text
/bands/
/bands/1/
/listings/2/
```

Cette approche permet de modifier le chemin
d'une route sans devoir modifier tous les liens
qui utilisent son nom, tant que les paramètres
nécessaires restent compatibles.

Les URL codées en dur ne bénéficient pas
de cette adaptation automatique.

Lorsqu'un nom de route est inconnu ou que les arguments
fournis ne permettent pas de construire l'URL demandée,
Django peut déclencher une exception `NoReverseMatch`.

L'absence d'un identifiant obligatoire a été vérifiée
expérimentalement dans le shell Django :

```python
from django.urls import reverse, NoReverseMatch

try:
    reverse('listing-detail')
except NoReverseMatch as e:
    print(type(e).__name__)
```

Résultat :

```text
NoReverseMatch
```

La résolution inverse ne consulte pas la base de données
pour vérifier l'existence de l'objet.

Par exemple :

```python
reverse('listing-detail', kwargs={'id': 999999})
```

Retourne :

```text
/listings/999999/
```

L'existence de la ressource est vérifiée ultérieurement,
lorsque la requête correspondante est traitée par la vue.

#### Navigation entre les vues

Les pages en liste comportent des liens dynamiques
vers les pages détaillées des objets correspondants.

Les pages détaillées comportent également des liens
permettant de revenir aux listes.

Une navigation commune vers les groupes, les annonces,
le formulaire de contact et la page À propos
est centralisée dans le template `base.html`.

Les liens utilisent les noms de routes
et bénéficient ainsi de la résolution inverse.

Les relations entre les modèles permettent également
de naviguer entre une annonce et son groupe associé,
ainsi qu'entre un groupe et ses annonces.

Les listes proposent également les liens de création :

```html
<a href="{% url 'band-create' %}">Créer un nouveau groupe</a>
<a href="{% url 'listing-create' %}">Créer une nouvelle annonce</a>
```

### Formulaire de contact avec Django Forms

Le formulaire de contact est défini indépendamment des modèles
métier. Il permet de récupérer, valider et exploiter les données
saisies par un utilisateur sans les enregistrer dans la base.

#### Définition du formulaire

Le fichier `listings/forms.py` contient la classe `ContactUsForm`,
qui hérite de `forms.Form` :

```python
from django import forms


class ContactUsForm(forms.Form):
    name = forms.CharField(required=False)
    email = forms.EmailField()
    message = forms.CharField(max_length=1000)
```

| Champ     | Type         | Obligatoire | Contrainte                           |
| --------- | ------------ | ----------- | ------------------------------------ |
| `name`    | `CharField`  | Non         | Chaîne vide autorisée                |
| `email`   | `EmailField` | Oui         | Format d'adresse électronique valide |
| `message` | `CharField`  | Oui         | 1000 caractères maximum              |

Le paramètre `required=False` rend le nom facultatif.
Les autres champs sont obligatoires par défaut.
La validation d'une adresse électronique ne garantit pas
que la boîte de messagerie correspondante existe.

#### Rendu HTML et protection CSRF

Le template `contact.html` hérite du gabarit commun
et utilise `form.as_p` pour générer les champs HTML :

```html
{% extends 'listings/base.html' %} {% block content %}

<h1>Contactez-nous</h1>
<p>Nous serions ravis de vous entendre !</p>
<form action="" method="post">
    {% csrf_token %} {{ form.as_p }}
    <input type="submit" value="Envoyer" />
</form>
{% endblock %}
```

La méthode POST transmet les données à l'URL courante.
La méthode de rendu `as_p` génère les champs, les libellés
associés et les erreurs éventuelles dans le HTML.

La balise `csrf_token` génère un champ masqué contenant
le jeton utilisé par le mécanisme de protection CSRF de Django.
Cette protection est distincte de la validation des champs.

Pendant P4C2, `novalidate` a été utilisé pour observer les erreurs
renvoyées par Django sans blocage préalable du navigateur.
Cet attribut ne désactive pas les contrôles côté serveur.
Depuis P4C3, il a été retiré : la validation native est active.

#### Traitement des requêtes GET et POST

La vue distingue les requêtes à l'aide de `request.method`.
Une requête GET crée un formulaire non lié aux données soumises.
Une requête POST transmet `request.POST` au constructeur :

```python
if request.method == 'POST':
    form = ContactUsForm(request.POST)
else:
    form = ContactUsForm()
```

| Instanciation                 | État du formulaire                    |
| ----------------------------- | ------------------------------------- |
| `ContactUsForm()`             | Non lié (`is_bound=False`)            |
| `ContactUsForm(request.POST)` | Lié (`is_bound=True`)                 |
| `ContactUsForm({})`           | Lié, même si le dictionnaire est vide |

Un formulaire lié n'est pas nécessairement valide.
`request.POST` est un `QueryDict` contenant les données
transmises par le formulaire, notamment le jeton CSRF.

Le formulaire est transmis au template via un dictionnaire
de contexte. Lorsqu'il est invalide, les valeurs saisies
sont conservées et les erreurs sont affichées.

#### Validation et normalisation des données

La méthode `is_valid()` vérifie la validité globale du formulaire.
Les valeurs nettoyées sont accessibles dans `cleaned_data`
après le déclenchement de la validation.

| Élément             | Rôle                                     |
| ------------------- | ---------------------------------------- |
| `request.POST`      | Données brutes de la requête             |
| `form.is_valid()`   | Résultat booléen de la validation        |
| `form.errors`       | Erreurs de validation                    |
| `form.cleaned_data` | Valeurs des champs nettoyées et validées |

Les champs `CharField` suppriment les espaces périphériques
par défaut (`strip=True`). Un nom facultatif vide peut donc
être représenté par une chaîne vide après nettoyage.

Les données nettoyées observées pendant les manipulations
sont notamment les suivantes :

```python
{
    'name': 'TEST P4C2',
    'email': 'test@example.com',
    'message': 'Test des données nettoyées.'
}
```

Le jeton CSRF n'apparaît pas dans ce dictionnaire, car il ne
constitue pas un champ déclaré de `ContactUsForm`.

Un formulaire invalide peut disposer d'un `cleaned_data`
partiel contenant les valeurs des champs valides.
La présence de ce dictionnaire ne garantit pas la validité
globale du formulaire. L'action métier doit rester
conditionnée au résultat de `is_valid()`.

La validation d'un `forms.Form` ne déclenche pas automatiquement
la sauvegarde d'un objet dans la base de données.

#### Configuration et simulation de l'envoi d'e-mail

Le fichier `merchex/settings.py` du projet contient
la configuration suivante :

```python
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
```

Le backend console écrit les messages dans le terminal
du serveur de développement. Aucun message n'est transmis
à un serveur SMTP ni au destinataire réel.

La fonction `send_mail()` est importée depuis `django.core.mail`.
Elle utilise les valeurs validées du formulaire pour construire
le message. Le nom facultatif est remplacé par `anonyme`
lorsqu'il est vide, à l'aide de l'opérateur Python `or`.

La configuration ne nécessite pas d'identifiants SMTP
ni de mot de passe de messagerie.

#### Implémentation de la vue de contact

La fonction `contact()` dans `listings/views.py` utilise
les imports suivants, en complément des imports existants :

```python
from django.core.mail import send_mail
from django.shortcuts import get_object_or_404, redirect, render
from listings.forms import ContactUsForm
```

Son implémentation finale est la suivante :

```python
def contact(request):
    if request.method == 'POST':
        form = ContactUsForm(request.POST)

        if form.is_valid():
            send_mail(
                subject=f'Message from {
                    form.cleaned_data["name"] or "anonyme"
                } via MerchEx Contact Us form',
                message=form.cleaned_data['message'],
                from_email=form.cleaned_data['email'],
                recipient_list=['admin@merchex.xyz'],
            )
            return redirect('email-sent')
    else:
        form = ContactUsForm()

    return render(request, 'listings/contact.html', {'form': form})
```

La syntaxe de la f-string sur plusieurs lignes est compatible
avec Python 3.12, utilisé dans le projet.

Un formulaire invalide est réaffiché sans exécution de
`send_mail()` et sans redirection. Un formulaire valide
permet de générer un e-mail simulé avant la redirection.

#### Page de confirmation et résolution inverse

Une vue supplémentaire est définie dans `listings/views.py` :

```python
def email_sent(request):
    return render(request, 'listings/email_sent.html')
```

La route correspondante est déclarée dans `merchex/urls.py` :

```python
path('email-sent/', views.email_sent, name='email-sent'),
```

La fonction `redirect('email-sent')` résout le chemin
à partir du nom de route et retourne une réponse de redirection.

Le template `email_sent.html` hérite de `base.html` :

```html
{% extends 'listings/base.html' %} {% block content %}

<h1>Email envoyé avec succès !</h1>
<p>
    Votre demande a bien été prise en compte. Nous reviendrons vers vous très
    prochainement.
</p>
{% endblock %}
```

Le message constitue une confirmation pédagogique :
le backend console ne réalise aucun envoi externe.

#### Cycle Post/Redirect/Get (PRG)

Avant l'introduction de la redirection, une soumission valide
retournait directement une page HTML avec HTTP `200 OK`.
L'actualisation de cette page pouvait provoquer une nouvelle
soumission et répéter l'action métier.

Un avertissement de resoumission a été observé dans le navigateur.
La resoumission n'a pas été confirmée volontairement pour
provoquer un deuxième envoi.

Le traitement final applique le cycle Post/Redirect/Get :

1. Le navigateur transmet le formulaire avec une requête POST.
2. Django valide les données et génère l'e-mail simulé.
3. La vue retourne une redirection HTTP `302`.
4. Le navigateur charge `/email-sent/` avec une requête GET.
5. La page de confirmation retourne HTTP `200 OK`.

```text
POST /contact-us/
        |
        +-- formulaire invalide --> HTTP 200 : formulaire et erreurs
        |
        +-- formulaire valide --> send_mail() --> HTTP 302
                                                       |
                                             GET /email-sent/
                                                       |
                                                   HTTP 200
```

L'actualisation de la page de confirmation produit alors
un nouveau GET sans répéter l'envoi simulé.

| Situation        | Statut HTTP | Action métier |
| ---------------- | ----------- | ------------- |
| GET Contact      | `200 OK`    | Aucune        |
| POST invalide    | `200 OK`    | Aucune        |
| POST valide      | `302 Found` | Envoi simulé  |
| GET Confirmation | `200 OK`    | Aucune        |

Le statut HTTP `200 OK` ne signifie donc pas nécessairement
que les données soumises sont valides.

PRG réduit le risque de resoumission lors d'une actualisation,
mais ne garantit pas l'idempotence de l'action métier,
notamment en cas de double clic ou de nouvelles requêtes POST.

Si la résolution de la route échoue après `send_mail()`,
une exception `NoReverseMatch` peut survenir alors que
l'action métier a déjà été exécutée. Ce scénario a été étudié
théoriquement, sans suppression de route dans le projet.

#### Limites de l'implémentation actuelle

Le formulaire est destiné à un environnement pédagogique local.
Les améliorations suivantes ne sont pas implémentées à ce stade :

- Configuration d'un service de messagerie réel.
- Utilisation d'une adresse d'expédition contrôlée par
  l'application et d'un en-tête `Reply-To` pour l'utilisateur.
- Gestion spécifique des échecs du service de messagerie.
- Protection complémentaire contre le spam et les doublons.
- Utilisation éventuelle d'un widget `Textarea` pour le message.
- Amélioration de l'accessibilité des erreurs et des confirmations.
- Tests automatisés du formulaire et de l'envoi d'e-mail.

Le champ Message reste actuellement un champ de saisie
sur une ligne, conformément à l'implémentation réalisée.

### Création d'objets avec Django ModelForm

Les formulaires de création dérivent de `forms.ModelForm`,
contrairement au formulaire de contact indépendant des modèles.
La classe `Meta` associe chaque formulaire à son modèle et
sélectionne les champs à exposer. `fields = '__all__'` inclut les
champs éditables ; `exclude` retire les champs indiqués.

#### Configuration définitive

Dans `listings/forms.py` :

```python
from django import forms
from listings.models import Band, Listing


class BandForm(forms.ModelForm):
    class Meta:
        model = Band
        exclude = ('active', 'official_homepage')


class ListingForm(forms.ModelForm):
    class Meta:
        model = Listing
        exclude = ('sold',)
```

La classe `ContactUsForm` existante reste inchangée.

| Formulaire  | Champs exposés                       | Valeurs initiales des champs exclus |
| ----------- | ------------------------------------ | ----------------------------------- |
| BandForm    | name, genre, biography, year_formed  | active=True, official_homepage=None |
| ListingForm | title, description, year, type, band | sold=False                          |

La description est obligatoire ; l'année de l'annonce est facultative.
Le champ `band` est un `ModelChoiceField` obligatoire, même si la
ForeignKey autorise NULL en base : `blank` reste False.
Les catégories restent Records, Clothing, Posters et Miscellaneous.
Les champs exclus ne figurent pas dans `cleaned_data` et leur
exclusion ne modifie ni le modèle ni ses migrations.

#### Vues de création et routage

Dans `listings/views.py`, les formulaires sont importés avec
`ContactUsForm`. Les nouvelles vues utilisent `render` et `redirect` :

```python
def band_create(request):
    if request.method == 'POST':
        form = BandForm(request.POST)
        if form.is_valid():
            band = form.save()
            return redirect('band-detail', band.id)
    else:
        form = BandForm()
    return render(request, 'listings/band_create.html', {'form': form})


def listing_create(request):
    if request.method == 'POST':
        form = ListingForm(request.POST)
        if form.is_valid():
            listing = form.save()
            return redirect('listing-detail', listing.id)
    else:
        form = ListingForm()
    return render(request, 'listings/listing_create.html', {'form': form})
```

Dans `merchex/urls.py` :

```python
path('bands/add/', views.band_create, name='band-create'),
path('listings/add/', views.listing_create, name='listing-create'),
```

Le segment `add` ne correspond pas au convertisseur `int` des routes
de détail. Les routes existantes sont conservées.

| Requête       | Résultat nominal                                |
| ------------- | ----------------------------------------------- |
| GET création  | 200, formulaire non lié                         |
| POST invalide | 200, formulaire lié et erreurs, aucune création |
| POST valide   | Sauvegarde puis 302                             |
| GET détail    | 200, instance créée                             |

#### Templates et validation

Les deux nouveaux templates héritent de `base.html`. Exemple :

```html
{% extends 'listings/base.html' %} {% block content %}
<h1>Créer un nouveau groupe</h1>
<form action="" method="post">
    {% csrf_token %} {{ form.as_p }}
    <input type="submit" value="Envoyer" />
</form>
{% endblock %}
```

Le formulaire des annonces reprend cette structure avec son titre.
Les trois formulaires utilisent la validation native du navigateur.
Les attributs générés incluent notamment `required` et `maxlength`.
La validation serveur par `is_valid()` reste indispensable ; la
protection CSRF joue un rôle distinct.

#### Persistance et limites

`form.save()` renvoie l'instance enregistrée, dont l'identifiant
est utilisé pour la résolution inverse et le cycle PRG.
`form.save(commit=False)` prépare une instance sans écriture ; cette
variante est étudiée mais non utilisée dans les vues actuelles.
La validation du formulaire ne garantit pas toute sauvegarde future :
les contraintes SQL restent applicables, et une modification ultérieure
peut rendre une instance invalide. `Model.save()` ne déclenche pas
automatiquement `full_clean()`.
Les vues ne disposent pas encore de contrôles d'accès spécifiques
ni de gestion explicite des erreurs d'intégrité SQL. Une sélection
explicite par `fields` limiterait l'exposition de futurs champs.
Ces améliorations ne sont pas implémentées dans ce chapitre.
Aucune nouvelle migration n'est nécessaire.

### Modification des objets avec ModelForm

Les classes BandForm et ListingForm servent aussi à modifier les objets.
Le paramètre `instance` désigne l'objet existant : en GET le formulaire
est prérempli ; en POST les données soumises sont liées à cette instance.

```python
def band_update(request, id):
    band = get_object_or_404(Band, id=id)
    if request.method == 'POST':
        form = BandForm(request.POST, instance=band)
        if form.is_valid():
            form.save()
            return redirect('band-detail', band.id)
    else:
        form = BandForm(instance=band)
    return render(request, 'listings/band_update.html', {'form': form})
```

La vue `listing_update` applique le même mécanisme avec ListingForm.
Les templates dédiés héritent de base.html, utilisent POST, le jeton CSRF
et `form.as_p`. Les liens de modification utilisent les routes nommées
`band-update` et `listing-update` depuis les listes et les détails.

| Situation           | Comportement                                    |
| ------------------- | ----------------------------------------------- |
| GET, objet existant | 200, formulaire prérempli                       |
| POST valide         | UPDATE, 302 puis GET 200 sur le détail          |
| POST invalide       | 200, formulaire lié et erreurs, sans sauvegarde |
| Objet inexistant    | 404 avec get_object_or_404()                    |

Les modifications valides conservent la clé primaire et les champs exclus
(active, official_homepage et sold). ListingForm permet de changer le groupe
associé ; les relations inverses reflètent alors la nouvelle clé étrangère.
Le champ band reste obligatoire dans le formulaire malgré null=True en base.
Les modèles et migrations restent inchangés. Les contrôles d'accès spécifiques
et la gestion explicite des erreurs SQL ne sont pas implémentés.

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

##### Relation directe

La relation directe permet d'accéder à l'objet `Band`
référencé par une instance de `Listing` :

```python
listing.band
```

Lorsque la clé étrangère contient une référence valide,
cet attribut permet d'accéder à l'instance du groupe associé.

Lorsque la clé étrangère vaut NULL,
l'attribut `listing.band` retourne `None`.

Cette relation est exploitée dans la vue détaillée
d'une annonce pour afficher le groupe associé
et proposer un lien vers sa page détaillée.

Le template utilise une condition `if/else`
pour éviter de générer un lien vers un groupe inexistant :

```html
{% if listing.band %}
<li>
    Groupe associé :
    <a href="{% url 'band-detail' listing.band.id %}">
        {{ listing.band.name }}
    </a>
</li>
{% else %}
<li>Groupe associé : Non renseigné</li>
{% endif %}
```

##### Relation inverse

Une clé étrangère permet également d'accéder
aux objets qui référencent une instance du modèle associé.

En l'absence d'un paramètre `related_name` personnalisé,
Django fournit un gestionnaire de relation inverse
nommé à partir du modèle source, suivi de `_set`.

Dans le projet, le gestionnaire `listing_set`
permet de retrouver les annonces associées à un groupe :

```python
band.listing_set.all()
```

Cette expression permet de récupérer les mêmes annonces
que la requête suivante :

```python
Listing.objects.filter(band=band)
```

Des critères supplémentaires peuvent également
être appliqués à la relation inverse.

Par exemple, pour récupérer uniquement les annonces
non vendues d'un groupe :

```python
band.listing_set.filter(sold=False)
```

Cet exemple de filtrage a été étudié sous la forme
d'un exercice de lecture de code.
Il n'est pas appliqué à la vue détaillée actuelle.

Dans le langage de templates Django,
les méthodes sans argument utilisables dans un template
peuvent être appelées implicitement, sans parenthèses.

La relation inverse est ainsi exploitée
dans `band_detail.html` :

```html
<h3>Annonces associées</h3>

<ul>
    {% for listing in band.listing_set.all %}
    <li>
        <a href="{% url 'listing-detail' listing.id %}">
            {{ listing.title }}
        </a>
    </li>
    {% empty %}
    <li>Aucune annonce associée.</li>
    {% endfor %}
</ul>
```

Le bloc `empty` permet d'afficher un contenu alternatif
lorsque la collection ne contient aucun objet.

##### Gestion des associations absentes

Il est nécessaire de distinguer plusieurs situations :

| Expression                          | Résultat en cas d'absence           |
| ----------------------------------- | ----------------------------------- |
| `listing.band`                      | `None` si la clé étrangère est NULL |
| `band.listing_set.all()`            | QuerySet vide                       |
| `Listing.objects.filter(band=band)` | QuerySet vide                       |
| `Band.objects.get(id=id)`           | Exception `DoesNotExist`            |
| `get_object_or_404(Band, id=id)`    | Exception `Http404`                 |

Un groupe existant sans annonce associée
reste une ressource valide.

De même, une annonce existante sans groupe associé
reste consultable.

Dans les vues détaillées actuelles,
ces deux situations produisent une réponse HTTP `200 OK`
et un contenu adapté dans le template.

Une collection vide ne déclenche pas automatiquement
une exception `DoesNotExist`.

La navigation bidirectionnelle entre les objets
a été vérifiée expérimentalement à l'aide
d'une annonce temporaire associée à un groupe historique.

L'annonce temporaire a ensuite été supprimée
afin de restaurer les données de référence.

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

| Migration                                                        | Opération                                      |
| ---------------------------------------------------------------- | ---------------------------------------------- |
| `0001_initial.py`                                                | Création du modèle Band                        |
| `0002_listing.py`                                                | Création du modèle Listing                     |
| `0003_band_active_band_biography_band_genre_and_more.py`         | Ajout de cinq champs à Band                    |
| `0004_listing_description_listing_sold_listing_type_and_more.py` | Ajout de quatre champs à Listing               |
| `0005_listing_band.py`                                           | Ajout d'une clé étrangère vers Band            |
| `0006_band_like_new.py`                                          | Ajout temporaire du champ like_new à Band      |
| `0007_remove_band_like_new.py`                                   | Suppression du champ like_new de Band          |
| `0008_listing_good_state.py`                                     | Ajout temporaire du champ good_state à Listing |
| `0009_remove_listing_good_state.py`                              | Suppression du champ good_state de Listing     |

Ces neuf migrations ont été générées avec `makemigrations`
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

Les migrations `0006` à `0009` ont été réalisées dans le cadre
de l'apprentissage des stratégies d'annulation et de correction
des migrations.

Le champ `like_new`, de type `BooleanField` avec `default=False`,
a été ajouté au modèle `Band` par la migration `0006`.

Cette migration a été appliquée, puis désappliquée
en ciblant la migration `0005`.

Le champ a ensuite été retiré du modèle et une migration
corrective `0007` a été générée. Les migrations `0006`
et `0007` ont été successivement appliquées.

Un exercice similaire a été réalisé sur le modèle `Listing`,
avec des contrôles finaux accompagnés.

Le champ `good_state`, de type `BooleanField` avec `default=True`,
a été ajouté par la migration `0008`, puis supprimé
par la migration corrective `0009`.

Les définitions finales des modèles `Band` et `Listing`
restent identiques à celles obtenues après la migration `0005`.

Les neuf migrations de l'application `listings` sont appliquées.
Les champs expérimentaux `like_new` et `good_state`
ne sont plus présents dans les modèles.

Les fichiers de migration sont destinés à être versionnés afin de permettre
la reproduction du schéma de la base de données.

La mise en place des vues en liste, des vues détaillées,
des routes nommées et de la navigation entre les objets
ne modifie pas les définitions des modèles.

Aucune migration supplémentaire n'a donc été nécessaire
pour implémenter l'opération Read de l'interface CRUD.

Le formulaire de contact repose sur `forms.Form` et non
sur une modification des modèles. Son implémentation,
la configuration du backend console et la page de confirmation
n'ont pas nécessité de nouvelle migration.
Les neuf migrations de l'application `listings` restent appliquées.

La commande `makemigrations --check --dry-run`
a confirmé l'absence de changement non représenté
par les migrations existantes.

#### Stratégies de gestion des migrations

Plusieurs stratégies permettent de gérer les modifications
non désirées et les divergences de migrations.

| Situation                            | Stratégie                           |
| ------------------------------------ | ----------------------------------- |
| Modification locale non désirée      | Annulation ciblée                   |
| Modification déjà partagée           | Création d'une migration corrective |
| Migrations divergentes compatibles   | Création d'une migration de fusion  |
| Migrations divergentes incompatibles | Résolution concertée et adaptée     |

##### Annulation ciblée d'une migration

La commande `migrate` permet de revenir à un état antérieur
du graphe des migrations.

Par exemple, dans l'état expérimental où `0006` est la dernière
migration appliquée, pour revenir à la migration `0005` :

```bash
python manage.py migrate listings 0005
```

La migration `0006` est désappliquée, mais son fichier
reste présent dans le repository.

La commande suivante permet de consulter l'état
d'application des migrations :

```bash
python manage.py showmigrations listings
```

Les migrations appliquées sont identifiées par `[X]`.
Les migrations non appliquées sont identifiées par `[ ]`.

L'annulation d'une migration ne modifie pas automatiquement
les définitions des modèles Python.

Il est donc nécessaire de distinguer :

- Les définitions des modèles dans `models.py`.
- Les fichiers et le graphe des migrations.
- L'historique des migrations appliquées.
- Le schéma physique de la base de données.

##### Correction d'une migration

Lorsqu'une migration a déjà été partagée, la création
d'une nouvelle migration corrective permet généralement
de préserver la cohérence de l'historique commun.

La démarche consiste à modifier le modèle,
générer une nouvelle migration puis l'appliquer :

```bash
python manage.py makemigrations
python manage.py migrate
```

La commande `makemigrations` compare les définitions
actuelles des modèles avec l'état décrit par les migrations
existantes, et non directement avec le schéma SQL.

Les migrations `0007` et `0009` illustrent cette stratégie
de correction par ajout d'une nouvelle migration.

##### Réversibilité structurelle et perte de données

Une migration réversible permet de revenir à un état
antérieur du schéma de la base de données.

Cette réversibilité ne garantit cependant pas
la récupération des données supprimées.

Par exemple, l'annulation d'une opération `AddField`
supprime la colonne correspondante et les valeurs
qu'elle contient.

La réapplication de cette migration recrée la colonne,
mais ne restaure pas automatiquement ses anciennes valeurs.

Une sauvegarde ou une stratégie de conservation des données
doit être envisagée avant toute opération potentiellement
destructive.

Ce comportement a été vérifié expérimentalement
dans un laboratoire indépendant du projet principal.

##### Conflits de migrations

Dans un contexte de développement collaboratif,
plusieurs développeurs peuvent générer indépendamment
des migrations à partir d'un même ancêtre.

Après la fusion de leurs contributions avec Git,
le graphe des migrations Django peut présenter
plusieurs nœuds terminaux.

Django détecte alors un conflit de migrations :

```text
CommandError: Conflicting migrations detected;
multiple leaf nodes in the migration graph
```

Le conflit résulte de la divergence du graphe
des dépendances et non de la seule numérotation
identique des fichiers de migration.

Une fusion Git réussie ne garantit donc pas
la cohérence du graphe des migrations Django.

##### Fusion de migrations compatibles

Lorsque les opérations sont compatibles, une migration
de fusion peut être générée avec la commande suivante :

```bash
python manage.py makemigrations --merge
```

Dans le scénario expérimenté, cette migration possède
deux dépendances et une liste `operations` vide.

Elle réunit les deux branches du graphe sans recréer
elle-même les champs concernés.

Les migrations dont elle dépend portent les opérations
de modification du schéma.

Les migrations peuvent ensuite être appliquées :

```bash
python manage.py migrate
```

L'option `--merge` ne garantit pas automatiquement
la compatibilité des opérations.

Il est nécessaire d'examiner les migrations concernées
avant de confirmer leur fusion et leur application.

##### Résolution de migrations incompatibles

Lorsque plusieurs migrations modifient un même champ
de manière incompatible, une simple migration de fusion
peut être insuffisante.

Les développeurs doivent déterminer ensemble
l'évolution souhaitée du modèle et adapter les migrations
en fonction de leur état de publication et d'application.

Lorsque les migrations sont exclusivement locales,
non publiées et non appliquées, une solution peut consister
à les remplacer par une migration cohérente.

Les migrations déjà partagées ou appliquées nécessitent
une stratégie adaptée afin de ne pas compromettre
les autres environnements.

Ce scénario d'incompatibilité a été étudié sous la forme
d'un diagnostic de code, sans application de migrations
incompatibles à la base de données.

##### Vérification de la cohérence des migrations

Les commandes suivantes permettent de réaliser
des contrôles complémentaires :

| Commande                                            | Objectif                                                    |
| --------------------------------------------------- | ----------------------------------------------------------- |
| `python manage.py check`                            | Exécuter les contrôles système Django                       |
| `python manage.py showmigrations`                   | Consulter l'état d'application des migrations               |
| `python manage.py makemigrations --check --dry-run` | Détecter les changements non représentés par les migrations |

Ces commandes ne remplacent pas une inspection
du schéma physique et des données lorsque celle-ci
est nécessaire.

##### Laboratoire expérimental indépendant

Un environnement nommé `merchex-migration-lab`
a été créé localement afin d'expérimenter les annulations
et les conflits de migrations sans modifier
le projet principal.

Ce laboratoire dispose :

- D'une copie indépendante du code source.
- D'une base de données SQLite distincte.
- D'un fichier `.env` et d'une clé secrète propres.
- D'un repository Git indépendant sans remote.
- De branches Git dédiées aux expérimentations.

L'environnement virtuel Python existant a été réutilisé
sans installation de dépendances supplémentaires.

L'application des migrations sur une base SQLite vierge
a permis de valider les 27 migrations Django disponibles,
dont les neuf migrations de l'application `listings`.

Les expérimentations ont notamment porté sur :

- L'ajout, l'annulation et la réapplication d'une migration.
- La perte de données consécutive à la suppression d'une colonne.
- La création de deux branches de migrations divergentes.
- La détection d'un conflit de migrations Django.
- La génération et l'application d'une migration de fusion.
- Le diagnostic de migrations incompatibles.

À l'issue des expérimentations, la branche principale
du laboratoire et le schéma de référence ont été restaurés.

Les fichiers de migration expérimentaux et les commits
du laboratoire ne sont pas intégrés au repository principal.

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
dans le shell Django ou dans les fonctions de vue :

- Création d'instances de modèles.
- Sauvegarde des objets avec `save()`.
- Création et sauvegarde avec `objects.create()`.
- Comptage des enregistrements avec `objects.count()`.
- Récupération des objets avec `objects.all()`.
- Récupération d'une instance avec `objects.get()`.
- Filtrage d'une collection avec `objects.filter()`.
- Vérification de l'existence d'objets avec `exists()`.
- Accès aux objets associés par des relations directes
  et inverses.

La base de données locale contient actuellement trois groupes
musicaux et trois annonces de démonstration.

Les vues `band_list()` et `listing_list()` récupèrent
les collections d'objets depuis la base de données
et les transmettent aux templates à l'aide
d'un dictionnaire de contexte.

Les vues `band_detail()` et `listing_detail()` récupèrent
une instance précise à partir de son identifiant
avec `get_object_or_404()`.

Les collections d'objets sont parcourues dynamiquement
dans les templates, sans dépendre d'un nombre fixe
d'enregistrements.

Les pages détaillées affichent les attributs des objets
et les informations relatives à leurs associations.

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

Les onze vues applicatives utilisent la fonction `render()`
pour générer une réponse HTML à partir de leur template
respectif lorsque le traitement nécessite un affichage.
La vue de contact retourne également une redirection
après une soumission valide. Les deux vues de création
redirigent après sauvegarde réussie. Les deux vues de modification
redirigent également après une sauvegarde valide.

Les fonctionnalités suivantes du langage de templates Django
ont été mises en pratique :

- Interpolation des variables.
- Transmission des données via un dictionnaire de contexte.
- Parcours des collections avec les boucles `for`.
- Transformation des valeurs affichées avec les filtres
  `upper` et `length`.
- Affichage conditionnel avec les instructions `if`,
  `elif` et `else`.
- Affichage des libellés de choix prédéfinis.
- Formatage des booléens avec le filtre `yesno`.
- Affichage de valeurs de remplacement avec le filtre `default`.
- Gestion des collections vides avec le bloc `empty`.
- Génération des liens avec la balise `url`.
- Accès aux attributs et aux relations des objets du modèle.
- Rendu automatique des champs et erreurs de formulaire
  avec `form.as_p`.
- Intégration du jeton CSRF avec la balise `csrf_token`.

Les filtres `upper` et `length`, ainsi que les structures
conditionnelles, ont notamment été expérimentés
dans l'ancienne page de présentation des groupes musicaux.

Cette page a ensuite été remplacée par une vue en liste
dédiée à la consultation des groupes.

La page `/bands/` affiche désormais les noms des groupes
et permet d'accéder à leurs pages détaillées.

La page `/listings/` affiche les titres des annonces
et permet d'accéder aux informations de chaque objet.

Les pages détaillées présentent les attributs des modèles
et les liens vers les objets associés lorsqu'ils existent.

Les pages À propos et Confirmation utilisent des templates
dont le contenu spécifique est statique.
La page Contact utilise désormais un formulaire dynamique,
avec un rendu dépendant des données soumises et des erreurs
de validation éventuelles.

Cette séparation des responsabilités améliore la lisibilité
et la maintenabilité du code.

#### Affichage des libellés de choix prédéfinis

Django fournit une méthode `get_FOO_display()`
pour les champs configurés avec `choices`,
où `FOO` correspond au nom du champ concerné.

Cette méthode permet d'afficher le libellé
associé à une valeur enregistrée en base de données.

Par exemple, dans le template détaillé d'un groupe :

```html
{{ band.get_genre_display }}
```

Et dans le template détaillé d'une annonce :

```html
{{ listing.get_type_display }}
```

Les templates affichent ainsi les libellés
plutôt que les codes stockés dans les champs
`genre` et `type`.

Les libellés actuels des catégories d'annonces
sont conservés sans modification des énumérations.

Aucune traduction supplémentaire des choix prédéfinis
n'a été implémentée à cette étape.

#### Formatage des booléens

Le filtre `yesno` permet d'associer des représentations
textuelles à des valeurs booléennes.

Dans le template détaillé d'un groupe :

```html
{{ band.active|yesno:"Oui,Non" }}
```

Dans le template détaillé d'une annonce :

```html
{{ listing.sold|yesno:"Vendu,À vendre" }}
```

Les valeurs booléennes stockées dans la base de données
sont ainsi présentées sous une forme adaptée
à l'interface utilisateur.

#### Gestion des valeurs absentes

Le filtre `default` permet d'afficher une valeur
de remplacement lorsqu'une expression est évaluée
comme fausse dans le template.

Par exemple :

```html
{{ band.official_homepage|default:"Non renseigné" }} {{
listing.description|default:"Non renseigné" }} {{
listing.get_type_display|default:"Non renseignée" }} {{
listing.year|default:"Non renseignée" }}
```

Ce filtre permet notamment de gérer les chaînes vides
et les valeurs `None`.

Il ne se limite pas aux valeurs NULL et peut également
remplacer d'autres valeurs évaluées comme fausses.

L'absence d'un groupe associé est traitée séparément
avec une condition `if/else`.

L'absence d'annonces associées à un groupe
est traitée à l'aide du bloc `empty`.

### Héritage des templates et mutualisation du HTML

La structure HTML commune aux différentes pages est centralisée
dans un gabarit de base `base.html`, conformément au principe
DRY (Don't Repeat Yourself).

Les onze templates de page héritent de ce gabarit
et définissent leur contenu spécifique.

Les fonctionnalités suivantes du langage de templates Django
ont été mises en pratique :

- Héritage d'un gabarit avec la balise `extends`.
- Définition des blocs personnalisables avec `block`
  et `endblock`.
- Mutualisation de la structure HTML commune.
- Centralisation du titre de l'onglet du navigateur
  et du chargement de la feuille de style.
- Centralisation de la navigation commune
  vers les groupes, les annonces, Contact et À propos.

Les liens de navigation sont définis dans `base.html`
à l'aide des noms de routes :

```html
<nav>
    <a href="{% url 'band-list' %}">Groupes</a>
    <a href="{% url 'listing-list' %}">Annonces</a>
    <a href="{% url 'contact' %}">Contact</a>
    <a href="{% url 'about' %}">À Propos</a>
</nav>
```

La page de confirmation hérite également de cette navigation.
Elle ne possède pas de lien dédié dans le menu commun.

Les templates enfants héritent ainsi de la navigation
sans devoir reproduire les liens dans chaque fichier.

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

Lors de l'implémentation du formulaire de contact,
une nouvelle règle CSS a été ajoutée afin d'ajuster
l'espacement des listes d'erreurs de validation :

```css
.errorlist {
    margin-bottom: -10px;
}
```

Le fichier `styles.css` reste disponible pour les prochaines
évolutions graphiques de l'application.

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

#### Vérification des stratégies de gestion des migrations

Des expérimentations complémentaires ont été réalisées
dans un laboratoire indépendant afin de vérifier
les mécanismes d'annulation et de fusion des migrations,
en complément des migrations correctives du projet principal.

| Test  | Objectif                                         | Résultat                         |
| ----- | ------------------------------------------------ | -------------------------------- |
| TP027 | Réversibilité structurelle et perte de données   | Réussi                           |
| TP028 | Création et détection d'un conflit de migrations | Réussi                           |
| TP029 | Fusion et application de migrations compatibles  | Réussi                           |
| TP030 | Diagnostic de migrations incompatibles           | Validé avec complément technique |

| Vérification                           | Résultat observé                                     |
| -------------------------------------- | ---------------------------------------------------- |
| Réversibilité structurelle             | Conforme — Colonne supprimée puis recréée            |
| Conservation des autres données        | Conforme — Annonce fictive conservée                 |
| Restauration des anciennes valeurs     | Non automatique — Valeur initiale perdue             |
| Réapplication d'une migration          | Conforme — Valeur par défaut utilisée                |
| Création de branches divergentes       | Conforme — Deux migrations issues du même ancêtre    |
| Fusion des contributions Git           | Conforme — Aucun conflit textuel                     |
| Détection d'un conflit Django          | Conforme — Deux nœuds terminaux détectés             |
| Génération d'une migration de fusion   | Conforme — Deux dépendances, aucune opération propre |
| Application des migrations fusionnées  | Conforme — Trois migrations appliquées               |
| Vérification du schéma SQL             | Conforme — Deux nouvelles colonnes présentes         |
| Diagnostic de migrations incompatibles | Validé — Analyse et démarche de résolution concertée |

Le test de réversibilité a été réalisé sur un champ
temporaire `reference` du modèle `Listing`.

| État de la migration expérimentale | Identifiant de l'annonce | Colonne reference | Valeur         |
| ---------------------------------- | ------------------------ | ----------------- | -------------- |
| Avant annulation                   | 1                        | Présente          | `REF-LAB-001`  |
| Après annulation                   | 1                        | Absente           | Non disponible |
| Après réapplication                | 1                        | Présente          | `''`           |

L'expérience a confirmé que la réapplication d'une migration
ne restaure pas automatiquement les données supprimées.

Les migrations divergentes ont été générées indépendamment
à partir de la migration `0009` :

- `0010_band_hometown.py`
- `0010_band_record_company.py`

Une migration de fusion `0011` a ensuite été générée
avec les deux migrations précédentes comme dépendances.

Les douze migrations de l'application `listings`
ont été appliquées avec succès dans le laboratoire.

Une inspection du schéma SQLite a confirmé la présence
des colonnes `hometown` et `record_company`,
toutes deux de type `varchar(100)`.

Les données temporaires ont été supprimées et les migrations
expérimentales désappliquées avant le retour
à la branche principale du laboratoire.

Le diagnostic des migrations incompatibles a été réalisé
sur un exemple de code. Aucune migration incompatible
n'a été appliquée.

#### Non-régression après les expérimentations de migrations

Une nouvelle campagne de tests de non-régression
a été réalisée dans le projet principal après l'application
des migrations `0006` à `0009` et les expérimentations
menées dans le laboratoire indépendant.

| Test   | Route          | Statut HTTP | Taille de la réponse | Résultat |
| ------ | -------------- | ----------- | -------------------- | -------- |
| TNR029 | `/hello/`      | `200 OK`    | 537 octets           | Conforme |
| TNR030 | `/about-us/`   | `200 OK`    | 230 octets           | Conforme |
| TNR031 | `/listings/`   | `200 OK`    | 579 octets           | Conforme |
| TNR032 | `/contact-us/` | `200 OK`    | 252 octets           | Conforme |

Les vérifications ont notamment confirmé :

- La conservation des trois groupes musicaux historiques.
- La conservation des trois annonces historiques.
- L'affichage du contenu attendu sur les quatre pages.
- Le maintien de l'héritage des templates.
- Le chargement de la feuille de style.
- L'absence de régression visuelle ou fonctionnelle
  sur les pages testées.

Les tailles des réponses HTTP sont restées identiques
à celles des campagnes précédentes.

La feuille de style a retourné un statut HTTP
`304 Not Modified`, confirmant le fonctionnement
du cache du navigateur.

Une réponse HTTP `404 Not Found` a été observée
pour la ressource `favicon.ico`, sans incidence
sur les quatre pages du périmètre testé.

Les quatre tests de non-régression ont été réalisés
en autonomie et les vingt critères de vérification
ont été satisfaits.

Les références à `/hello/` dans les campagnes précédentes
correspondent à l'état historique du projet
avant l'implémentation de l'interface Read.

#### Vérification des vues en liste et des vues détaillées

L'implémentation de l'opération Read de l'interface CRUD
a fait l'objet de vérifications fonctionnelles
sur les modèles `Band` et `Listing`.

Quatre scénarios ont été définis afin de formaliser
les résultats des manipulations guidées,
de l'exercice d'autonomie et des contrôles complémentaires.

| Test  | Objectif                                      | Critères | Résultat |
| ----- | --------------------------------------------- | -------- | -------- |
| TP031 | Lecture des données : listes et détails       | 7/7      | Validé   |
| TP032 | Routage dynamique et gestion des erreurs HTTP | 7/7      | Validé   |
| TP033 | Relations et navigation bidirectionnelle      | 8/8      | Validé   |
| TP034 | Robustesse du routage et cohérence technique  | 7/7      | Validé   |
| Total | Quatre scénarios                              | 29/29    | Validé   |

Les scénarios TP031 à TP033 réutilisent les preuves
obtenues pendant les manipulations guidées
et l'exercice de réalisation des vues des annonces.

Le scénario TP034 correspond à des vérifications
complémentaires réalisées sur le projet.

Les relations inverses et certains contrôles techniques
ont été mis en pratique avec accompagnement.

Les manipulations précédentes ne sont pas comptabilisées
comme de nouvelles exécutions indépendantes.

##### Lecture des collections et des instances

Les contrôles ont notamment porté sur :

- La récupération dynamique des collections d'objets.
- La récupération d'une instance à partir de son identifiant.
- La transmission des données aux templates.
- L'affichage des attributs des modèles.
- L'affichage des libellés des choix prédéfinis.
- Le formatage des valeurs booléennes.
- La gestion des champs dont la valeur est absente.
- La génération des liens entre les listes et les détails.

Les trois groupes historiques ont été consultés
avec succès dans leurs pages détaillées.

| Route       | Statut HTTP | Taille de la réponse |
| ----------- | ----------- | -------------------- |
| `/bands/1/` | `200 OK`    | 685 octets           |
| `/bands/2/` | `200 OK`    | 683 octets           |
| `/bands/3/` | `200 OK`    | 687 octets           |

Les pages détaillées des annonces historiques
ont également été vérifiées manuellement.

##### Gestion des erreurs HTTP et robustesse du routage

Une tentative de consultation d'un groupe inexistant
avec `objects.get()` a volontairement provoqué
une réponse HTTP `500 Internal Server Error`.

Après remplacement de cette méthode
par `get_object_or_404()`, le même type de requête
a retourné une réponse HTTP `404 Not Found`.

Des identifiants incompatibles avec le convertisseur `int`
ont également été utilisés afin de vérifier
le rejet des chemins invalides.

| Vérification                       | Résultat observé            |
| ---------------------------------- | --------------------------- |
| Groupe inexistant avant correction | `500 Internal Server Error` |
| Groupe inexistant après correction | `404 Not Found`             |
| Annonce supprimée                  | `404 Not Found`             |
| `/bands/abc/`                      | `404 Not Found`             |
| `/listings/abc/`                   | `404 Not Found`             |
| URL sans slash final               | `301 Moved Permanently`     |

Les requêtes vers les chemins contenant
des identifiants non numériques ont été rejetées
par le mécanisme de résolution des URL.

Les requêtes vers une ressource inexistante
avec un identifiant numérique valide sont prises
en charge par la vue et `get_object_or_404()`.

Lors de la consultation d'une annonce supprimée,
la requête `/listings/4` a produit une redirection
HTTP `301` vers `/listings/4/`.

La requête suivante a retourné HTTP `404`,
confirmant l'absence de cette ressource.

Cette redirection correspond au mécanisme
d'ajout du slash final de Django lorsque
la configuration et les routes le permettent.

##### Vérification des routes nommées

Les liens entre les pages en liste et détaillées
ont été vérifiés dans le navigateur.

La résolution inverse a également été expérimentée
dans le shell Django à l'aide de `reverse()`.

| Expression                                         | Résultat observé    |
| -------------------------------------------------- | ------------------- |
| `reverse('band-list')`                             | `/bands/`           |
| `reverse('band-detail', args=[1])`                 | `/bands/1/`         |
| `reverse('listing-detail', kwargs={'id': 2})`      | `/listings/2/`      |
| `reverse('listing-detail', kwargs={'id': 999999})` | `/listings/999999/` |
| `reverse('listing-detail')`                        | `NoReverseMatch`    |

L'exception `NoReverseMatch` a été volontairement
provoquée et interceptée dans le shell Django.

Cette vérification confirme que la résolution inverse
dépend de la configuration des routes
et des arguments fournis, et non de l'existence
de l'objet correspondant en base de données.

##### Vérification des relations directes et inverses

Une annonce temporaire a été créée depuis
l'administration Django afin de vérifier
la navigation bidirectionnelle entre les modèles.

L'annonce a été associée au groupe historique De La Soul.

| Vérification                         | Résultat observé                                   |
| ------------------------------------ | -------------------------------------------------- |
| Accès au groupe depuis une annonce   | Conforme — Relation directe                        |
| Accès aux annonces depuis un groupe  | Conforme — Relation inverse                        |
| Lien Groupe vers Annonce             | Conforme                                           |
| Lien Annonce vers Groupe             | Conforme                                           |
| Annonce sans groupe associé          | Conforme — Message de remplacement                 |
| Groupe sans annonce associée         | Conforme — Bloc `empty`                            |
| Suppression de l'annonce temporaire  | Conforme — Ressource introuvable après suppression |
| Conservation des données historiques | Conforme                                           |

Les pages détaillées du groupe et de l'annonce
temporaire ont retourné un statut HTTP `200 OK`
pendant l'expérimentation.

L'annonce temporaire a ensuite été supprimée
de manière ciblée.

La page détaillée du groupe affiche de nouveau
le message indiquant qu'aucune annonce n'est associée.

La consultation de l'annonce supprimée
retourne un statut HTTP `404 Not Found`.

Les trois groupes et les trois annonces historiques
ont été conservés.

Aucune donnée temporaire créée pendant cet exercice
ne reste dans la base locale.

##### Cohérence technique après implémentation

Les commandes de vérification suivantes ont été exécutées
avec succès :

| Commande                                            | Résultat observé                                |
| --------------------------------------------------- | ----------------------------------------------- |
| `python manage.py check`                            | System check identified no issues (0 silenced). |
| `python manage.py makemigrations --check --dry-run` | No changes detected                             |
| `python manage.py showmigrations listings`          | Neuf migrations appliquées                      |

Aucune modification des modèles ni migration supplémentaire
n'a été nécessaire pour implémenter les fonctionnalités
de consultation et de navigation.

Les définitions des modèles, les choix prédéfinis
et l'historique des migrations du projet
sont conservés.

#### Non-régression après implémentation de l'interface Read

Une nouvelle campagne de tests de non-régression
a été réalisée après l'implémentation des vues en liste
et détaillées, des routes nommées et de la navigation
entre les objets associés.

| Test   | Route          | Statut HTTP | Taille de la réponse | Résultat |
| ------ | -------------- | ----------- | -------------------- | -------- |
| TNR033 | `/bands/`      | `200 OK`    | 738 octets           | Conforme |
| TNR034 | `/listings/`   | `200 OK`    | 981 octets           | Conforme |
| TNR035 | `/about-us/`   | `200 OK`    | 347 octets           | Conforme |
| TNR036 | `/contact-us/` | `200 OK`    | 369 octets           | Conforme |

Le remplacement de `/hello/` par `/bands/`
constitue une évolution fonctionnelle volontaire
et non une régression.

Les vérifications ont notamment porté sur :

- La conservation des groupes et annonces historiques.
- L'affichage dynamique des collections.
- Le fonctionnement de la navigation commune.
- L'héritage du template `base.html`.
- La conservation du contenu des pages À propos et Contact.
- L'absence d'erreur inattendue sur les pages vérifiées.

Les tailles des réponses HTML ont évolué
à la suite des modifications des templates
et de l'ajout de la navigation.

Ces tailles constituent des informations descriptives
et ne sont pas utilisées comme indicateurs
de performance ou comme critères suffisants
de non-régression.

Les scénarios TNR033 et TNR034 réutilisent
les preuves obtenues après le nettoyage
des données temporaires.

Les scénarios TNR035 et TNR036 ont fait l'objet
d'une vérification finale complémentaire.

Les quatre scénarios fonctionnels et les quatre tests
de non-régression ont été validés.

Parmi ces huit scénarios, cinq ont été validés
par réutilisation des preuves existantes
et trois ont été finalisés avec de nouveaux contrôles.

Aucune régression inattendue n'a été constatée
sur le périmètre vérifié.

#### Vérification du formulaire de contact et du cycle PRG

Les fonctionnalités introduites avec Django Forms ont fait
l'objet de cinq scénarios fonctionnels, fondés sur les
manipulations réalisées dans le navigateur et le terminal.

| Test  | Objectif                                           | Critères | Résultat |
| ----- | -------------------------------------------------- | -------- | -------- |
| TP035 | Définition et rendu du formulaire                  | 5/5      | Validé   |
| TP036 | Traitement GET/POST et conservation des valeurs    | 4/4      | Validé   |
| TP037 | Validation, erreurs et normalisation               | 7/7      | Validé   |
| TP038 | Envoi conditionnel d'e-mail simulé                 | 5/5      | Validé   |
| TP039 | Post/Redirect/Get et prévention de la resoumission | 5/5      | Validé   |
| Total | Cinq scénarios                                     | 26/26    | Validé   |

Les cinq scénarios réutilisent les preuves obtenues pendant
l'étude du chapitre et ne constituent pas cinq nouvelles
exécutions indépendantes.

##### Rendu, traitement et validation

Les contrôles ont notamment porté sur les trois champs,
leurs attributs HTML, les associations entre libellés et champs,
la présence du jeton CSRF et le rendu avec `form.as_p`.

Les requêtes GET et POST ont été distinguées et les valeurs
saisies ont été conservées après soumission d'un formulaire lié.

Les erreurs d'adresse électronique invalide et de message
obligatoire ont été observées dans le navigateur.
Le nom facultatif a été accepté et les erreurs ont disparu
après correction des valeurs invalides.

Le nettoyage des espaces périphériques du nom et du message
ainsi que l'absence du jeton CSRF dans `cleaned_data`
ont été confirmés dans le terminal.

##### Simulation des envois d'e-mail

Deux soumissions valides ont été réalisées avant
l'introduction de la redirection :

| Vérification          | Résultat observé                |
| --------------------- | ------------------------------- |
| Utilisateur identifié | Objet contenant `TEST P4C2`     |
| Utilisateur anonyme   | Objet contenant `anonyme`       |
| Expéditeur            | `test@example.com`              |
| Destinataire          | `admin@merchex.xyz`             |
| Corps du message      | Conforme aux données saisies    |
| Backend               | Console — aucun envoi SMTP réel |
| POST invalide         | Aucun nouvel e-mail généré      |

Les deux POST valides et le POST invalide ont retourné
HTTP `200 OK` avant l'introduction du cycle PRG.

Les adresses et contenus utilisés sont fictifs.
Les identifiants de messages et noms de machines
présents dans les logs locaux ne sont pas reproduits.

##### Vérification du cycle Post/Redirect/Get

Une actualisation après un POST sans redirection a provoqué
un avertissement de resoumission dans le navigateur.

Après l'introduction de la page de confirmation,
les résultats suivants ont été observés le 15 décembre 2026 :

| Heure locale | Requête                      | Statut HTTP | Taille de la réponse |
| ------------ | ---------------------------- | ----------- | -------------------- |
| 12:03:49     | GET `/contact-us/`           | `200 OK`    | 1123 octets          |
| 12:04:29     | POST `/contact-us/` valide   | `302 Found` | 0 octet              |
| 12:04:29     | GET `/email-sent/`           | `200 OK`    | 530 octets           |
| 12:05:25     | GET `/email-sent/`           | `200 OK`    | 530 octets           |
| 12:05:43     | GET `/email-sent/`           | `200 OK`    | 530 octets           |
| 12:05:54     | GET `/contact-us/`           | `200 OK`    | 1123 octets          |
| 12:06:15     | POST `/contact-us/` invalide | `200 OK`    | 1336 octets          |

La soumission valide a généré un seul e-mail simulé.
Les deux actualisations de la confirmation n'ont produit
ni avertissement de resoumission ni nouvel e-mail.
Le POST invalide a réaffiché le formulaire avec ses erreurs,
sans redirection ni envoi supplémentaire.

##### Cohérence technique après implémentation

| Commande                                            | Résultat observé                                |
| --------------------------------------------------- | ----------------------------------------------- |
| `python manage.py check`                            | System check identified no issues (0 silenced). |
| `python manage.py makemigrations --check --dry-run` | No changes detected                             |
| `python manage.py showmigrations listings`          | Neuf migrations appliquées                      |

Les commandes ci-dessus sont exprimées depuis le répertoire
contenant `manage.py`. Elles ont également été exécutées
avec succès depuis la racine du repository en utilisant
le chemin `merchex/manage.py`.

Aucune modification de modèle ni nouvelle migration
n'a été nécessaire. Aucun objet de modèle n'est créé
par le traitement du formulaire de contact.

#### Non-régression après implémentation du formulaire de contact

| Test   | Route          | Statut HTTP | Taille de la réponse | Résultat |
| ------ | -------------- | ----------- | -------------------- | -------- |
| TNR037 | `/bands/`      | `200 OK`    | 832 octets           | Conforme |
| TNR038 | `/listings/`   | `200 OK`    | 1075 octets          | Conforme |
| TNR039 | `/about-us/`   | `200 OK`    | 441 octets           | Conforme |
| TNR040 | `/contact-us/` | `200 OK`    | 1123 octets          | Conforme |

Deux contrôles complémentaires ont été effectués sur les
pages détaillées et rattachés aux scénarios existants :

| Scénario associé | Route          | Statut HTTP | Taille de la réponse |
| ---------------- | -------------- | ----------- | -------------------- |
| TNR037           | `/bands/2/`    | `200 OK`    | 777 octets           |
| TNR038           | `/listings/1/` | `200 OK`    | 827 octets           |

Les vérifications visuelles ont confirmé la présence
des trois groupes et des trois annonces historiques,
des quatre liens de navigation et des liens vers les détails.

Par rapport à la campagne précédente, les réponses HTML
des pages Groupes, Annonces et À propos ont augmenté
chacune de 94 octets. Cette évolution est cohérente
avec l'ajout des deux liens dans le gabarit commun.
La page Contact a augmenté de 754 octets, ce qui est
cohérent avec l'intégration du formulaire et de la navigation.
Ces tailles ne constituent pas des indicateurs de performance.

Les scénarios TNR039 et TNR040 réutilisent les preuves
obtenues lors des contrôles du formulaire et de la navigation.
Les scénarios TNR037 et TNR038 ont été finalisés avec de
nouveaux contrôles des listes et des pages détaillées.

Les cinq travaux pratiques et les quatre tests de non-régression
ont été validés. Parmi ces neuf scénarios, sept réutilisent
des preuves existantes et deux ont nécessité de nouveaux contrôles.
Aucune régression inattendue n'a été constatée sur le périmètre testé.

Les vérifications sont manuelles. Aucun nouveau contrôle
indépendant du chargement CSS, aucune inspection SQL exhaustive
et aucun test automatisé supplémentaire n'ont été réalisés
dans cette campagne.

#### Vérification de la création avec ModelForm

| Test  | Objectif                                         | Résultat |
| ----- | ------------------------------------------------ | -------- |
| TP040 | Génération et rendu du ModelForm                 | Validé   |
| TP041 | Création, validation serveur, persistance et PRG | Validé   |
| TP042 | Exclusion et valeurs par défaut                  | Validé   |
| TP043 | Création d'annonces et relations ForeignKey      | Validé   |
| TP044 | Validation native des trois formulaires          | Validé   |
| TP045 | Nettoyage atomique des données temporaires       | Validé   |

Les six scénarios réutilisent les preuves des manipulations.

##### Créations et persistance observées

| Objet temporaire     | ID  | Configuration                      | Valeurs observées                                   |
| -------------------- | --- | ---------------------------------- | --------------------------------------------------- |
| TEST P4C3 BAND 01    | 4   | Tous les champs éditables          | active=False, official_homepage=https://example.com |
| TEST P4C3 BAND 02    | 5   | active et official_homepage exclus | active=True, official_homepage=None                 |
| TEST P4C3 LISTING 01 | 5   | sold et description exclus         | sold=False, description vide, band_id=5             |
| TEST P4C3 LISTING 02 | 6   | sold exclu                         | sold=False, description renseignée, band_id=5       |

Les quatre POST valides ont retourné 302, suivis d'un GET détail 200.
La soumission d'un groupe avec l'année 2022 a retourné 200 avec
une erreur de validation ; aucun objet invalide n'a été enregistré.
La relation inverse du groupe 5 a été vérifiée via `listing_set`.
La limite HTML de 1000 caractères de Biography, les choix de Listing
et le caractère obligatoire de Description ont été contrôlés.
Les soumissions vides des trois formulaires ont été bloquées par
le navigateur après activation de la validation native.

##### Nettoyage et cohérence technique

Les deux annonces puis les deux groupes temporaires ont été supprimés
dans une transaction atomique, après vérification des références.
Les trois groupes et trois annonces historiques (ID 1, 2, 3 pour
chaque modèle) restent présents, avec les associations historiques
à NULL. Aucun des quatre objets de test ne subsiste.
Les commandes `check`, `makemigrations --check --dry-run` et
`showmigrations listings` confirment l'absence d'anomalie système,
l'absence de migration à générer et les neuf migrations appliquées.

#### Non-régression après implémentation de la création

| Test   | Route          | Statut HTTP | Taille de la réponse | Résultat |
| ------ | -------------- | ----------- | -------------------- | -------- |
| TNR041 | `/bands/`      | `200 OK`    | 887 octets           | Conforme |
| TNR042 | `/listings/`   | `200 OK`    | 1136 octets          | Conforme |
| TNR043 | `/about-us/`   | `200 OK`    | 441 octets           | Conforme |
| TNR044 | `/contact-us/` | `200 OK`    | 1112 octets          | Conforme |

Contrôles complémentaires rattachés aux scénarios existants :

| Scénario | Route            | Statut HTTP | Taille      |
| -------- | ---------------- | ----------- | ----------- |
| TNR041   | `/bands/add/`    | `200 OK`    | 1418 octets |
| TNR042   | `/listings/add/` | `200 OK`    | 1728 octets |

Les listes historiques, les liens de création, la navigation et la page
À propos ont été vérifiés visuellement. Les tailles HTTP sont descriptives.
Les six travaux pratiques et les quatre tests de non-régression sont
validés : six scénarios réutilisent les preuves et quatre font l'objet
de nouveaux contrôles. Aucune régression détectée dans ce périmètre.
Ces tests restent manuels ; aucun nouveau contrôle indépendant du CSS,
des détails historiques après nettoyage ou test automatisé n'a été réalisé.

#### Vérifications de la modification avec ModelForm

| Référence | Scénario                                                                                   | Résultat |
| --------- | ------------------------------------------------------------------------------------------ | -------- |
| TP046     | Route, vue, template et préremplissage Band                                                | Validé   |
| TP047     | Modification valide et conservation des champs exclus Band                                 | Validé   |
| TP048     | POST Band invalide, erreur de validation côté serveur et absence de modification persistée | Validé   |
| TP049     | Navigation vers les formulaires Update des deux modèles                                    | Validé   |
| TP050     | Modification Listing, conservation de sold et changement de ForeignKey                     | Validé   |
| TP051     | Réponses 404 et nettoyage transactionnel ciblé                                             | Validé   |
| TNR045    | Consultation des listes et détails                                                         | Validé   |
| TNR046    | Conservation des attributs historiques pendant le nettoyage                                | Validé   |
| TNR047    | Accès HTTP aux formulaires Create                                                          | Validé   |
| TNR048    | Contrôles Django et migrations                                                             | Validé   |

Les modifications valides ont produit HTTP 302 puis 200. Un POST Band
avec une année invalide a produit HTTP 200 avec erreurs ; les données
persistées sont restées inchangées. Les deux routes Update ont retourné
404 pour un identifiant inexistant. Les deux routes Create retournent 200.

Le nettoyage atomique a supprimé uniquement les deux objets temporaires ;
les trois groupes et trois annonces historiques ont été conservés, avec
comparaison de tous leurs attributs avant et après le nettoyage.
Les commandes check, makemigrations --check --dry-run et migrate --plan
n'ont signalé ni anomalie ni migration à appliquer.

Six TP et quatre TNR sont validés, dont huit sur preuves réutilisées.
Le POST Listing invalide, le cycle Create complet après P4C4 et un rollback
provoqué n'ont pas fait l'objet de nouveaux essais indépendants.
Ces vérifications manuelles ne constituent pas une couverture automatisée.

#### Bilan cumulé des vérifications

| Catégorie                        | Scénarios validés |
| -------------------------------- | ----------------- |
| Travaux pratiques et diagnostics | 51/51             |
| Tests de non-régression          | 48/48             |
| Total                            | 99/99             |

Ce bilan correspond aux scénarios pédagogiques,
aux expérimentations et aux vérifications manuelles
réalisés depuis le début de la formation.

Les critères intermédiaires, les manipulations guidées
et les preuves réutilisées ne sont pas comptabilisés
comme des scénarios supplémentaires.

Il ne constitue pas un indicateur de couverture
automatisée du code.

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
        ├── forms.py
        ├── migrations/
        │   ├── __init__.py
        │   ├── 0001_initial.py
        │   ├── 0002_listing.py
        │   ├── 0003_band_active_band_biography_band_genre_and_more.py
        │   ├── 0004_listing_description_listing_sold_listing_type_and_more.py
        │   ├── 0005_listing_band.py
        │   ├── 0006_band_like_new.py
        │   ├── 0007_remove_band_like_new.py
        │   ├── 0008_listing_good_state.py
        │   └── 0009_remove_listing_good_state.py
        ├── models.py
        ├── static/
        │   └── listings/
        │       └── styles.css
        ├── templates/
        │   └── listings/
        │       ├── about.html
        │       ├── band_create.html
        │       ├── band_detail.html
        │       ├── band_list.html
        │       ├── band_update.html
        │       ├── base.html
        │       ├── contact.html
        │       ├── email_sent.html
        │       ├── listing_create.html
        │       ├── listing_detail.html
        │       ├── listing_list.html
        │       └── listing_update.html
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

## Prochaines étapes

La prochaine étape consiste à implémenter la suppression des objets
depuis l'interface personnalisée afin de compléter le CRUD.

Les modèles, les migrations et les données de référence
sont conservés à ce stade du projet.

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
