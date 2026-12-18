# Tests et vérifications

[Retour au README principal](../README.md)

## Stratégie de vérification

Le projet a été vérifié progressivement par des manipulations guidées et
autonomes, des tests manuels navigateur/terminal, des diagnostics et des scripts
de contrôle. Les TP et TNR réutilisent souvent des preuves déjà recueillies :
ils ne représentent pas autant d’exécutions indépendantes ni des tests
automatisés Django. L’analyse statique du commit 20 a identifié un import
`django.test` dans `merchex/listings/tests.py`, mais aucune classe ni définition
`test*` dans ce fichier. Aucune découverte ou exécution de tests automatisés
n’a été réalisée lors de cet audit ; la couverture globale reste inconnue.

Les tailles des réponses HTML sont des observations descriptives, pas des
mesures de performance ni des critères suffisants de non-régression. Les
scénarios ci-dessous distinguent résultats observés, théorie et contrôles non
réalisés. Avant P4C5, les onze vues applicatives avaient été vérifiées
manuellement : les GET nominaux avaient retourné HTTP 200.

## Contrôles de l’environnement

Audit statique macOS du 18 décembre 2026 : commit 20, état Git visible
inchangé, 5/5 dépendances épinglées conformes, 14 routes dont 13 applicatives,
13 vues et deux suppressions dans les branches POST. Les formulaires Delete
POST, jetons CSRF, liens nommés, héritage et boutons submit sont présents.
Aucun nouveau test HTTP, import Django ou accès SQLite lors de cet audit.

Depuis la racine du repository, avec `.venv` activé :

```bash
python -m pip check
python merchex/manage.py check
python merchex/manage.py makemigrations --check --dry-run
python merchex/manage.py showmigrations listings
python merchex/manage.py migrate --plan
```

Depuis `merchex/`, utiliser `python manage.py` à la place de
`python merchex/manage.py`. `showmigrations` sans nom d’application permet de
voir l’ensemble des migrations.

| Contrôle | Résultat de référence |
| --- | --- |
| pip check | No broken requirements found |
| check | System check identified no issues (0 silenced). |
| makemigrations --check --dry-run | No changes detected |
| showmigrations listings | 9 migrations appliquées lors des contrôles historiques |
| migrate --plan | No planned migration operations. |

Ces contrôles ont été répétés au fil des chapitres. Après publication de P4C5,
les contrôles de dépendances, de configuration et d’absence de migrations
prévues ont été confirmés sur Windows et macOS. Ils ne constituent pas une
inspection exhaustive du schéma physique ou des données.

## Données de référence

| Modèle | Identifiants historiques | Objets |
| --- | --- | --- |
| Band | 1, 2, 3 | De La Soul, Cut Copy, Foo Fighters |
| Listing | 1, 2, 3 | Affiche De La Soul, T-shirt Cut Copy, affiche Foo Fighters |

Les titres complets figurent dans
[Installation](installation.md#données-de-démonstration). Les trois annonces
historiques ont `band_id=None` dans l’état final observé. Les identifiants de
test ci-dessous sont historiques et spécifiques aux bases utilisées ; ne pas les
réutiliser automatiquement.

Pour tout essai destructif : utiliser des objets temporaires distinctement
identifiés, relever leurs IDs, vérifier noms et relations, conserver un
instantané des attributs historiques, puis comparer l’état final. Ne jamais
effectuer de suppression globale ou réinitialiser inutilement la base. Les bases
SQLite Windows et macOS sont indépendantes.

## Campagnes historiques : templates, modèles et administration

Les quatre pages historiques ont été vérifiées après introduction de l’héritage
des templates et du CSS : GET 200, contenu dynamique, filtres et conditions,
gabarit commun, règle CSS temporaire ajoutée puis retirée. Les réponses CSS
200/304 confirmaient le chargement et le cache.

Après les migrations 0003/0004, la personnalisation de l’administration, la
migration 0005 et les expérimentations de migrations, le même tableau de tailles
a été observé :

| Route historique | HTTP | Octets |
| --- | --- | ---: |
| `/hello/` | 200 | 537 |
| `/about-us/` | 200 | 230 |
| `/listings/` | 200 | 579 |
| `/contact-us/` | 200 | 252 |

Les campagnes ont confirmé l’absence de régression dans leur périmètre ; CSS 200
après 0003/0004, puis 304 dans les campagnes suivantes. TNR029–032 correspondent
aux quatre routes dans l’ordre du tableau après les migrations 0006–0009 et le
laboratoire : vingt critères satisfaits, contrôles autonomes, données
historiques conservées. Le favicon a retourné 404 sans incidence sur les pages
testées. `/hello/` a ensuite été remplacé volontairement par `/bands/`.

### Administration

| Modèle | Create | Read | Update | Delete |
| --- | --- | --- | --- | --- |
| Band | Validé | Validé | Validé | Validé |
| Listing | Validé | Validé | Validé | Validé |

Vérifications : authentification superutilisateur, validation des champs
obligatoires, `__str__()`, colonnes `list_display`, modification, confirmation
de suppression individuelle et groupée. Les objets temporaires ont été supprimés ;
les six objets historiques sont restés présents.

### Relations et intégrité après migration 0005

| Scénario | Résultat |
| --- | --- |
| Groupe temporaire | Créé et enregistré |
| Annonce associée | Relation enregistrée |
| Suppression Band | SET_NULL : annonce conservée, référence NULL |
| `full_clean()` sur Listing avec référence inexistante | ValidationError sans écriture |
| Sauvegarde invalide dans une transaction | IntegrityError, rollback vérifié |

La sélection du groupe et la colonne BAND ont été contrôlées dans
l’administration. Nettoyage ciblé, trois groupes et trois annonces conservés,
aucune donnée temporaire ou référence orpheline observée sur ce périmètre. Les
quatre pages historiques ont aussi été vérifiées à nouveau.

## Laboratoire indépendant des migrations

`merchex-migration-lab` : copie indépendante du code, SQLite et `.env`
distincts, clé propre, Git sans remote et branches expérimentales ;
environnement virtuel existant réutilisé. Initialisation d’une base vierge : 27
migrations Django, dont neuf de listings, appliquées.

| Scénario | Objectif | Résultat |
| --- | --- | --- |
| TP027 | Réversibilité structurelle et perte de données | Réussi |
| TP028 | Création et détection d’un conflit | Réussi |
| TP029 | Fusion et application de migrations compatibles | Réussi |
| TP030 | Diagnostic de migrations incompatibles | Validé avec complément technique |

Le champ temporaire `reference` d’une annonce fictive (ID 1) a illustré la perte
de données :

| Étape | Colonne | Valeur |
| --- | --- | --- |
| Avant annulation | Présente | REF-LAB-001 |
| Après annulation | Absente | Non disponible |
| Après réapplication | Présente | `''` (valeur par défaut) |

L’annonce et les autres données ont été conservées. Deux branches issues de 0009
ont produit `0010_band_hometown.py` et `0010_band_record_company.py`. La fusion
Git sans conflit textuel n’a pas empêché Django de détecter deux nœuds
terminaux. Une migration 0011 à deux dépendances et opérations vides a réuni les
branches ; trois migrations ont alors été appliquées (douze de listings au
total). L’inspection SQLite a confirmé les deux colonnes `hometown` et
`record_company` de type `varchar(100)`.

Le diagnostic d’incompatibilité s’est limité à une analyse de code : aucune
migration incompatible appliquée. Les données temporaires et migrations
expérimentales ont été retirées/désappliquées avant restauration de la branche
et du schéma de référence. Aucun fichier ni commit du laboratoire n’est intégré
au projet principal.

## Read — P4C1

| Scénario | Objectif | Critères |
| --- | --- | ---: |
| TP031 | Listes et détails | 7/7 |
| TP032 | Routage et erreurs HTTP | 7/7 |
| TP033 | Relations et navigation bidirectionnelle | 8/8 |
| TP034 | Robustesse et cohérence | 7/7 |

Total 29/29. TP031–033 mutualisent les preuves guidées et autonomes ; TP034
comporte des contrôles complémentaires. Relations inverses et certains contrôles
avec accompagnement.

Lecture : collections et instances récupérées dynamiquement, contexte,
attributs, libellés, booléens, champs absents, navigation. Les trois détails
Band ont retourné 200 (IDs 1/2/3 : 685/683/687 octets), les détails Listing ont
aussi été vérifiés manuellement.

| Vérification | Résultat |
| --- | --- |
| Groupe absent avec `get()` avant correction | HTTP 500 volontairement observé |
| Après `get_object_or_404()` | HTTP 404 |
| `/bands/abc/`, `/listings/abc/` | HTTP 404 |
| `/listings/4` après suppression de l’annonce | 301 vers `/listings/4/`, puis 404 |
| `reverse('band-list')` | `/bands/` |
| `reverse('band-detail', args=[1])` | `/bands/1/` |
| `reverse('listing-detail', kwargs={'id': 2})` | `/listings/2/` |
| `reverse('listing-detail', kwargs={'id': 999999})` | `/listings/999999/` même sans objet |
| `reverse('listing-detail')` | NoReverseMatch interceptée dans le shell |

Une annonce temporaire associée à De La Soul a permis de vérifier accès ORM
direct/inverse, liens Groupe→Annonce et Annonce→Groupe, pages GET 200,
remplacement si annonce sans groupe, bloc `empty` si groupe sans annonce. Après
suppression ciblée : détail absent 404, message de collection vide, six objets
historiques conservés. Les contrôles Django/migrations étaient conformes.

## Contact — P4C2

| Scénario | Objectif | Critères |
| --- | --- | ---: |
| TP035 | Définition et rendu | 5/5 |
| TP036 | GET/POST et valeurs conservées | 4/4 |
| TP037 | Validation, erreurs, nettoyage | 7/7 |
| TP038 | Envoi simulé conditionnel | 5/5 |
| TP039 | PRG et resoumission | 5/5 |

Total 26/26, preuves réutilisées. Champs et attributs HTML, labels, CSRF,
`form.as_p`, valeurs conservées et erreurs de format email/message obligatoire
vérifiés. Nom facultatif accepté ; les erreurs ont disparu après correction
des valeurs invalides. Espaces du nom/message nettoyés ; jeton absent
de `cleaned_data`. Exemple de données nettoyées : nom TEST P4C2, email
test@example.com, message « Test des données nettoyées. ».

Avant PRG : deux POST valides (nom TEST P4C2 puis anonyme) et un invalide, tous
HTTP 200 ; sujet contenant TEST P4C2 ou anonyme, expéditeur fictif
`test@example.com`, destinataire de démonstration
`admin@merchex.xyz`, corps et backend console conformes, aucun e-mail pour le
POST invalide. Un avertissement de resoumission a été observé sans confirmer un
deuxième envoi.

Après PRG, campagne du 15 décembre 2026 :

| Requête / événement | HTTP | Octets |
| --- | --- | ---: |
| GET Contact | 200 | 1123 |
| POST Contact valide | 302 | 0 |
| GET Confirmation | 200 | 530 |
| Deux actualisations de Confirmation | 200 | 530 chacune |
| Nouveau GET Contact | 200 | 1123 |
| POST Contact invalide | 200 | 1336 |

Un seul e-mail simulé après le POST valide ; pas de nouvel envoi ni
d’avertissement lors des actualisations ; POST invalide sans envoi ni
redirection. Les adresses de test sont fictives, les noms de machines et
identifiants de messages ne sont pas reproduits. Modèles et migrations
inchangés. Les contrôles Django ont été exécutés depuis `merchex/` et depuis
la racine via `merchex/manage.py`.

## Create — P4C3

| Scénario | Vérification |
| --- | --- |
| TP040 | Génération/rendu ModelForm |
| TP041 | Création, validation serveur, persistance, PRG |
| TP042 | Exclusions et valeurs par défaut |
| TP043 | Création Listing et ForeignKey |
| TP044 | Validation native des trois formulaires |
| TP045 | Nettoyage atomique |

Six scénarios validés sur preuves réutilisées.

| Objet temporaire | ID | Configuration et résultat |
| --- | ---: | --- |
| TEST P4C3 BAND 01 | 4 | Tous champs éditables : active=False, official_homepage=https://example.com |
| TEST P4C3 BAND 02 | 5 | active/homepage exclus : True/None |
| TEST P4C3 LISTING 01 | 5 | sold/description exclus : False, description vide, band_id=5 |
| TEST P4C3 LISTING 02 | 6 | sold exclu : False, description renseignée, band_id=5 |

Ces configurations successives sont historiques, non la définition finale de
ListingForm. Quatre POST valides : 302 puis GET détail 200. Band année 2022 :
POST 200 avec erreur, aucun objet invalide enregistré. Relation inverse du Band
5 vérifiée, Biography max 1000, choix Listing et Description obligatoire
contrôlés. Les formulaires Contact/Create vides ont été bloqués par la
validation native après retrait de `novalidate` en P4C3 (utilisé en P4C2).

Nettoyage atomique : deux annonces puis deux groupes supprimés après contrôle
des références. Six objets historiques et associations NULL préservés, aucun des
quatre objets de test restant. Check, dry-run et neuf migrations appliquées
conformes.

## Update — P4C4

| Référence | Scénario | Résultat |
| --- | --- | --- |
| TP046 | Band route/vue/template et préremplissage | Validé |
| TP047 | Band modification valide et champs exclus | Validé |
| TP048 | Band POST invalide côté serveur | Validé |
| TP049 | Navigation Update des deux modèles | Validé |
| TP050 | Listing modification, sold préservé et changement de ForeignKey | Validé |
| TP051 | 404 et nettoyage atomique | Validé |
| TNR045 | Listes et détails | Validé |
| TNR046 | Conservation des attributs historiques | Validé |
| TNR047 | GET formulaires Create | Validé |
| TNR048 | Contrôles Django et migrations | Validé |

Band temporaire ID 6 : SP→AR, année 2010→2015, nom/biographie modifiés,
active=False et homepage=https://example.com préservés. Listing temporaire ID 7 :
POST→CLOT, année 2010→2015, titre/description modifiés, sold=True préservé,
band_id 6→2. Les modifications valides ont retourné 302 puis 200 ; relations
inverses contrôlées. Band année 2022, validation native désactivée pour le test :
POST 200 avec erreur et aucune modification persistée. Deux GET Update pour
identifiant absent : 404. Les deux GET Create ont retourné 200.

Nettoyage ciblé : Listing 7 puis Band 6 supprimés dans une transaction, tous les
attributs des six historiques comparés avant/après, association inverse
temporaire retirée. Check, dry-run et plan de migration conformes. Six TP et
quatre TNR validés, huit sur preuves réutilisées.

Limites : POST Listing invalide non testé indépendamment en HTTP, cycle Create
complet non rejoué, contenu vide des formulaires Create non revérifié
visuellement à cette occasion, rollback du nettoyage P4C4 non provoqué.

## Delete — P4C5

TP052 et TNR049 consolident les manipulations et preuves de publication Windows,
complétées par les contrôles de reprise macOS, sans nouveaux essais destructifs
redondants.

| Scénario | Résultat observé |
| --- | --- |
| GET confirmation Band et Listing | Affichage sans suppression |
| Abandon avant POST | Objet conservé |
| POST Band et Listing | Suppression puis redirection 302 vers la liste respective |
| Objet absent / supprimé | 404 |
| POST rejeté par CSRF | 403 |
| Band temporaire supprimé avec annonce associée | Listing conservé, band_id=None |
| Listing temporaire supprimé | Suppression ciblée, autres objets préservés |
| Nettoyage final Windows | Trois Band et trois Listing historiques, zéro objet temporaire |

Les objets temporaires Windows étaient Band 6 (TEST P4C5 BAND 01) et Listing 7
(TEST P4C5 LISTING 01). Ces IDs ne sont pas des cibles de test permanentes. Les
attributs et associations des six historiques ont été comparés à l’instantané
initial Windows et préservés. L’exercice autonome Listing Delete a confirmé la
logique de suppression. Le Listing était déjà dissocié après SET_NULL ; la
suppression d’un Listing encore associé à un Band existant n’a pas été testée
séparément. Une correction HTML périphérique a été nécessaire ;
aucun changement de modèle ni migration supplémentaire.

Sur macOS : code synchronisé sur le commit fonctionnel, trois groupes et trois
annonces, associations NULL, aucun objet supplémentaire. Les titres
des annonces 2 et 3 correspondent au README et au référentiel principal :
aucun point final. Un relevé de transition comportait des points finaux ;
l’origine de cette divergence documentaire n’est pas démontrée. La base Windows et la base
Mac ne sont pas démontrées identiques octet par octet. Aucune comparaison
exhaustive de tous les attributs Windows/macOS n’a été effectuée dans cette
reprise. TP052 est validé, TNR049 clôturé avec cette réserve documentaire.

## Tests de non-régression — campagnes P4C1 à P4C4

Toutes les mesures du tableau correspondent à des GET 200, en octets. Les
références TNR figurent dans l’ordre des quatre routes : Band, Listing, À
propos, Contact.

| Campagne | Références | `/bands/` | `/listings/` | `/about-us/` | `/contact-us/` |
| --- | --- | ---: | ---: | ---: | ---: |
| Read | TNR033–036 | 738 | 981 | 347 | 369 |
| Contact | TNR037–040 | 832 | 1075 | 441 | 1123 |
| Create | TNR041–044 | 887 | 1136 | 441 | 1112 |

Read : remplacement de `/hello/` volontaire ; navigation, héritage, contenus et
données historiques vérifiés. Sur huit scénarios TP/TNR, cinq réutilisent les
preuves et trois sont finalisés par nouveaux contrôles (TNR033/034 réutilisés,
TNR035/036 complémentaires).

Contact : GET `/bands/2/` (HTTP 200, 777 octets) et `/listings/1/` (HTTP 200, 827 octets) rattachés à
TNR037/038. Les trois premières pages ont augmenté de 94 octets, Contact de 754 ;
cohérent avec navigation et formulaire, pas indicateur de performance.
TNR039/040 réutilisés, TNR037/038 complétés ; sept des neuf scénarios
réutilisés. Aucun nouveau contrôle indépendant CSS, inspection SQL exhaustive ou
test automatisé supplémentaire.

Create : GET `/bands/add/` (HTTP 200, 1418 octets) et `/listings/add/` (HTTP 200, 1728 octets), rattachés à
TNR041/042. Listes, liens, navigation et À propos confirmés ; six scénarios sur
dix réutilisés, quatre nouveaux contrôles. Pas de nouveau contrôle indépendant
CSS, des détails historiques après nettoyage ni de test automatisé.

Update : voir les quatre TNR045–048 ci-dessus. Delete : voir TP052/TNR049.
Aucune régression inattendue constatée dans les périmètres respectifs ; ces
conclusions ne valent pas pour tous les comportements possibles.

## Transactions et nettoyage des données

Expérimentation antérieure (distincte des nettoyages P4C3/P4C4) : un Band
temporaire a été enregistré puis supprimé ; un Listing avec référence
inexistante créé en mémoire a déclenché `ValidationError` lors de `full_clean()`.
Une tentative `save()` dans `transaction.atomic()` a produit `IntegrityError`
(`FOREIGN KEY constraint failed`). Avec SQLite, le contrôle peut être différé
jusqu’à la validation externe. L’exception a été interceptée hors du bloc
atomique et `exists()` a retourné `False`, confirmant l’absence de
persistance invalide : rollback
démontré dans ce scénario.

Les nettoyages atomiques P4C3/P4C4 ont réussi sans provoquer volontairement un
rollback P4C4. Ne pas confondre atomicité, réussite de la transaction et
expérimentation d’un rollback. Voir [Dépannage](troubleshooting.md) pour les
exceptions et les scripts externes.

## Vérifications d’accessibilité

Campagne ciblée antérieure à P4C5 : inspection DOM des listes `ul` et `ol`
(enfants directs LI/SCRIPT/TEMPLATE autorisés, absence de texte direct non vide)
et règles Axe DevTools `list` et `listitem`.

| Page | Listes | li | Enfants directs invalides | Textes directs invalides | Axe list/listitem |
| --- | ---: | ---: | ---: | ---: | --- |
| `/bands/1/` | 2 | 5 | 0 | 0 | Passées |
| `/bands/` | 1 | 3 | 0 | 0 | Passées |
| `/listings/1/` | 1 | 5 | 0 | 0 | Passées |
| `/listings/` | 1 | 3 | 0 | 0 | Passées |

Total : 5 listes, 16 li, aucune structure invalide observée ; huit résultats de
règles ciblées sur quatre pages. Les quatre signalements statiques axe-linter
n’ont pas été reproduits dans ces états rendus. Les branches conditionnelles,
collections réellement vides et associations effectives n’ont pas toutes été
testées. Pas d’audit RGAA exhaustif ni de revendication de conformité générale.
La correction HTML périphérique P4C5 est distincte de cette campagne.

## Contrôles avant publication

Le commit fonctionnel P4C5 `9fffb3c91fdced4c59734a0fca5a7807bfbfaa2a` contient
exclusivement six fichiers de fonctionnalité (vues, routes, quatre templates
dont deux nouveaux). Les contrôles Git et Django ont été effectués ; Flake8 sans
violation sur views.py et urls.py sous Windows, Black conforme sur urls.py mais
reformaterait views.py. Voir [Dépannage](troubleshooting.md) pour les outils.

Pour une publication future, contrôler les modifications et indexer
explicitement les fichiers voulus :

```bash
git status -sb
git diff --check
git diff --cached --check
git diff --cached --stat
```

Exclure `.env`, SQLite, environnements virtuels et sauvegardes. Vérifier la
concordance après push/fetch. Aucun contrôle futur n’est présenté ici comme déjà
exécuté.

## Synthèse de la couverture

| Registre pédagogique | Total clôturé |
| --- | ---: |
| Travaux pratiques et diagnostics | 52/52 |
| Tests de non-régression | 49/49 (une réserve dans TNR049) |
| Total | 101/101 clôturés |

Ces comptes incluent les scénarios antérieurs aux tableaux détaillés. Critères
intermédiaires et preuves réutilisées ne sont pas des tests additionnels ;
aucune couverture automatisée du code ne peut être déduite de ce bilan.

## Ressources complémentaires

- [Fonctionnalités CRUD](crud.md)
- [Dépannage](troubleshooting.md)
