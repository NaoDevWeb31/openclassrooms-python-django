# Fonctionnalités CRUD

[Retour au README principal](../README.md)

## Vue d’ensemble

Les opérations de gestion des objets sont disponibles dans l’administration
Django et dans l’interface personnalisée. Les vérifications manuelles couvrent
les deux modèles.

| Opération | Band | Listing | Administration |
| --- | --- | --- | --- |
| Create | Implémentée | Implémentée | Implémentée |
| Read | Implémentée | Implémentée | Implémentée |
| Update | Implémentée | Implémentée | Implémentée |
| Delete | Implémentée | Implémentée | Implémentée |

Le formulaire de contact est indépendant des modèles métier : il ne constitue
pas une opération Create de Band ou Listing.

### Tableau des routes

Configuration : [`urls.py`](../merchex/merchex/urls.py) ; fonctions :
[`views.py`](../merchex/listings/views.py) ; templates :
[`templates/listings/`](../merchex/listings/templates/listings/).

| Chemin | Nom de route | Vue | Template | Usage |
| --- | --- | --- | --- | --- |
| `/bands/` | band-list | band_list | band_list.html | Liste dynamique |
| `/bands/<int:id>/` | band-detail | band_detail | band_detail.html | Détail dynamique |
| `/bands/add/` | band-create | band_create | band_create.html | Création |
| `/bands/<int:id>/change/` | band-update | band_update | band_update.html | Modification |
| `/bands/<int:id>/delete/` | band-delete | band_delete | band_delete.html | Confirmation de suppression |
| `/listings/` | listing-list | listing_list | listing_list.html | Liste dynamique |
| `/listings/<int:id>/` | listing-detail | listing_detail | listing_detail.html | Détail dynamique |
| `/listings/add/` | listing-create | listing_create | listing_create.html | Création |
| `/listings/<int:id>/change/` | listing-update | listing_update | listing_update.html | Modification |
| `/listings/<int:id>/delete/` | listing-delete | listing_delete | listing_delete.html | Confirmation de suppression |
| `/about-us/` | about | about | about.html | Présentation statique |
| `/contact-us/` | contact | contact | contact.html | Formulaire dynamique |
| `/email-sent/` | email-sent | email_sent | email_sent.html | Confirmation statique |
| `/admin/` | Administration Django | Site intégré | Templates intégrés | Gestion authentifiée |

Les quatorze routes (treize applicatives et administration) ont été confirmées
par analyse statique de `urls.py` au commit fonctionnel du 18 décembre 2026.
Le préfixe local est `http://127.0.0.1:8000`.

## Create — Création

En GET, la vue construit un ModelForm non lié ; en POST elle lie les données
transmises. Si `is_valid()` est vrai, `save()` persiste une nouvelle instance
puis `redirect()` redirige vers son détail. Un POST invalide réaffiche le
formulaire lié avec erreurs sans création.

Exemple représentatif pour Band (voir le fichier source pour le formatage exact) :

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
```

Listing suit le même cycle avec ListingForm et `listing-detail`. Les champs
exclus et valeurs initiales sont définis dans
[Architecture](architecture.md#formulaires). Les listes proposent les liens «
Créer un nouveau groupe » et « Créer une nouvelle annonce » via les noms de
routes `band-create` et `listing-create`.

`form.save()` renvoie l’instance persistée dont l’identifiant sert à la
redirection. `form.save(commit=False)` prépare une instance sans écriture ;
cette variante a été étudiée mais n’est pas utilisée dans ces vues. Une instance
peut devenir invalide après modification : les contraintes SQL restent
applicables et `save()` ne déclenche pas automatiquement `full_clean()`.

## Read — Consultation

| Vue | Récupération ORM | Contexte | Donnée |
| --- | --- | --- | --- |
| `band_list()` | `Band.objects.all()` | bands | QuerySet |
| `band_detail()` | `get_object_or_404(Band, id=id)` | band | Instance Band |
| `listing_list()` | `Listing.objects.all()` | listings | QuerySet |
| `listing_detail()` | `get_object_or_404(Listing, id=id)` | listing | Instance Listing |

Les listes parcourent les collections avec `for` et ne dépendent pas du nombre
d’objets en base. Les détails présentent les attributs de l’instance demandée et
ses associations. Le convertisseur `int` capture les chiffres du segment,
fournit un entier à la vue sous le nom `id`, sans vérifier son existence en
base. Les chemins `add/` ne correspondent pas à ce convertisseur.

Exemple de lien généré par un template :

```html
<a href="{% url 'band-detail' band.id %}">{{ band.name }}</a>
```

Les pages de détail permettent de revenir aux listes et de naviguer vers les
objets associés. Les pages À propos et confirmation ont un contenu spécifique
statique ; les listes, détails et formulaires sont dynamiques.

## Update — Modification

Les mêmes ModelForms sont réutilisés grâce au paramètre `instance`.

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

Listing utilise le même mécanisme avec ListingForm et `listing-detail`. En GET,
les champs sont préremplis. En POST, la sauvegarde modifie l’objet existant,
préserve sa clé primaire et les champs exclus (`active`, `official_homepage`,
`sold`). Une modification de `band` actualise la relation inverse. Les liens
Update existent dans les listes et les détails ; les templates dédiés héritent
de `base.html`.

## Delete — Suppression

Les vues `band_delete()` et `listing_delete()` récupèrent l’objet avec
`get_object_or_404()` et utilisent leurs templates de confirmation dédiés. Des
liens de suppression ont été ajoutés aux pages de détail.

- GET : identification dynamique de l’objet et affichage de la confirmation,
  aucune suppression.
- Abandon : aucune suppression tant qu’aucun POST de confirmation n’est
  effectué.
- POST accepté : suppression de l’objet avec `delete()`, puis redirection vers
  `band-list` ou `listing-list`.
- Objet absent : HTTP 404. Jeton CSRF manquant ou invalide : HTTP 403 lorsque le
  contrôle CSRF rejette la requête.

Le formulaire de confirmation utilise POST et `{% csrf_token %}`. Le cycle est
commun aux deux modèles ; la conséquence relationnelle diffère (voir
ci-dessous). Les messages flash ont été étudiés mais ne sont pas implémentés.
Aucune nouvelle migration n’a été nécessaire.

## Mécanismes transversaux

### Formulaires liés et validation

| Instanciation | État |
| --- | --- |
| `ContactUsForm()` | Non lié (`is_bound=False`) |
| `ContactUsForm(request.POST)` | Lié (`is_bound=True`) |
| `ContactUsForm({})` | Lié malgré des données vides |
| `BandForm(instance=band)` | Non lié, initialisé depuis l’instance |
| `BandForm(request.POST, instance=band)` | Lié à des données et à l’instance |

`request.POST` est un QueryDict contenant les données brutes, dont le jeton
CSRF. Les données nettoyées et les erreurs sont accessibles après validation :

| Élément | Rôle |
| --- | --- |
| `request.POST` | Données brutes |
| `form.is_valid()` | Résultat booléen de la validation |
| `form.errors` | Erreurs de validation |
| `form.cleaned_data` | Valeurs des champs nettoyées |

Les CharField retirent les espaces périphériques par défaut (`strip=True`). Un
nom facultatif vide devient une chaîne vide ; un formulaire invalide peut avoir
un `cleaned_data` partiel. Le jeton CSRF n’est pas un champ déclaré de
ContactUsForm et ne figure pas dans `cleaned_data`. L’action métier reste
conditionnée à `is_valid()`.

Les formulaires de contact, de création et de modification utilisent la
validation native du navigateur (attributs `required`, `maxlength` selon les
champs) et la validation serveur. `novalidate` a été utilisé en P4C2 pour observer les erreurs serveur, puis
retiré en P4C3. En P4C4 la validation native a été temporairement contournée
pour tester un POST Band invalide ; voir [Tests](testing.md). La validation native ne remplace jamais
`is_valid()`.

Structure commune du formulaire Create/Update (la confirmation Delete n’utilise
pas de ModelForm) :

```html
<form action="" method="post">
    {% csrf_token %}
    {{ form.as_p }}
    <input type="submit" value="Envoyer" />
</form>
```

`action=""` soumet à l’URL courante ; `form.as_p` génère les champs, leurs
libellés et les erreurs. Les templates héritent du gabarit commun.

### Post/Redirect/Get (PRG)

| Situation | HTTP | Effet |
| --- | --- | --- |
| GET Contact/Create | 200 | Affichage du formulaire non lié |
| GET Update | 200 | Formulaire prérempli |
| GET Delete | 200 | Confirmation, aucune suppression |
| POST formulaire invalide (Contact/Create/Update) | 200 | Formulaire lié, erreurs, aucune action métier |
| POST valide Contact | 302 | E-mail simulé puis redirection vers confirmation |
| POST valide Create/Update | 302 | Persistance puis redirection vers le détail |
| POST valide Delete | 302 | Suppression puis redirection vers la liste |
| GET après redirection | 200 nominal | Affichage de la cible, pas de répétition automatique du POST |

Le statut 200 ne prouve pas qu’un formulaire soumis est valide. PRG réduit le
risque de resoumission lors d’une actualisation, mais ne garantit pas
l’idempotence (double clic ou nouveaux POST). Avant PRG, le formulaire de
contact retournait directement 200 et le navigateur avertissait d’une
resoumission ; le second envoi n’a pas été volontairement provoqué à cette
occasion. Voir [Notes pédagogiques](learning-notes.md#requêtes-http-et-formulaires)
pour le cas théorique d’échec de redirection après l’action métier.

### Protection CSRF

`csrf_token` génère un champ masqué contenant le jeton utilisé par Django. La
protection est distincte de la validation des champs et de l’autorisation. Le
refus HTTP 403 a été observé pour les tests Delete. Il ne démontre pas à lui
seul la sécurité complète de l’application.

### Gestion des erreurs HTTP et résolution inverse

| Situation | Exception / mécanisme | HTTP nominal |
| --- | --- | --- |
| Ressource existante | Aucune | 200 |
| Objet absent, `get()` non intercepté | DoesNotExist | 500 possible |
| Objet absent, `get_object_or_404()` | Http404 | 404 |
| Identifiant incompatible ou route inconnue | Résolution d’URL (Resolver404) | 404 |
| Collection vide | QuerySet vide, pas DoesNotExist | 200 |
| URL sans slash final, si applicable | Redirection Django | 301 observé |
| POST rejeté par CSRF | Middleware CSRF | 403 |

Les vues de détail, modification et suppression utilisent `get_object_or_404()`.
Le nom de route (`name` dans `path()`) permet de modifier le chemin sans
réécrire tous les liens, à condition de conserver les arguments compatibles.

```html
{% url 'band-detail' band.id %}
{% url 'band-detail' id=band.id %}
```

```python
from django.urls import reverse
reverse('band-list')                      # /bands/
reverse('band-detail', args=[1])          # /bands/1/
reverse('listing-detail', kwargs={'id': 2})  # /listings/2/
```

La résolution inverse ne consulte pas la base :
`reverse('listing-detail', kwargs={'id': 999999})` construit `/listings/999999/`.
Un nom inconnu ou un argument obligatoire absent peut déclencher
`NoReverseMatch` ; voir les expériences dans [Tests](testing.md).

## Relations et intégrité

La page d’une annonce utilise `if listing.band` avant de générer un lien vers
`band-detail` ; sinon elle affiche « Groupe associé : Non renseigné ». Le détail
Band parcourt `band.listing_set.all` avec `for/empty` et propose des liens vers
`listing-detail` ; le bloc vide affiche « Aucune annonce associée. ».
Un groupe sans annonce et une annonce sans groupe restent
consultables.

La modification du groupe associé actualise la relation inverse ; la suppression
d’une annonce ne supprime pas le groupe. La suppression d’un Band conserve les
Listing associés et met `band_id` à `None` grâce à SET_NULL. Ce dernier effet
a été démontré en P4C5, puis le Listing temporaire dissocié a été supprimé.
Le scénario distinct de suppression d’un Listing encore associé à un Band
existant n’a pas été démontré séparément. Voir
[Architecture](architecture.md#relations-entre-les-modèles) pour la définition
des relations et [Tests](testing.md) pour les résultats.

## Limites fonctionnelles

Pas de contrôles d’accès spécifiques aux vues CRUD ni de gestion explicite des
erreurs d’intégrité SQL dans ces vues. Une sélection explicite par `fields`
limiterait l’exposition éventuelle de futurs champs de modèle. Ces améliorations
ne sont pas implémentées. L’administration dispose de ses propres contrôles de
permissions. Les preuves existantes ne remplacent pas un audit de sécurité ni
une suite automatisée exhaustive.

## Ressources complémentaires

- [Architecture](architecture.md)
- [Tests et vérifications](testing.md)
