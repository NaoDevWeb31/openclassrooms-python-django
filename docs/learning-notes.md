# Notes pédagogiques

[Retour au README principal](../README.md)

## Contexte de la formation

Merch Exchange est le projet fil rouge du cours OpenClassrooms « Débutez avec le
framework Django », suivi via EdFlex dans un parcours de formation Python. Le
cours officiel est terminé. Ces notes synthétisent les apprentissages
effectivement abordés ; elles ne constituent pas une transcription intégrale du
cours ni un bilan de compétences professionnelles confirmées.

## Partie 1 — Plan de cours

Découvrir le cadre de la formation, le projet pratique d’objets musicaux de
collection et les objectifs : construire progressivement une application Django,
de la modélisation à l’interface de gestion.

## Partie 2 — Fondamentaux de Django et architecture MVT

- Configurer le projet, créer l’application `listings` et organiser les
  responsabilités MVT.
- Définir les premiers modèles et manipuler la base SQLite à l’aide de l’ORM.
- Associer les URL à des vues et produire du HTML avec les templates, le
  contexte et les structures de contrôle.
- Mutualiser la structure HTML, la navigation et les fichiers statiques ;
  différencier le code applicatif et la présentation.

Les filtres `upper` et `length` et les conditions ont été expérimentés dans
l’ancienne présentation des groupes. L’architecture actuelle est décrite dans
[Architecture](architecture.md).

## Partie 3 — Administration et gestion des données

- Enrichir les modèles avec des types adaptés, énumérations, valeurs par défaut,
  champs facultatifs et validateurs.
- Distinguer les règles de validation Django des contraintes d’intégrité SQL.
- Manipuler les relations directes et inverses et comprendre les effets des
  stratégies de suppression.
- Gérer les deux modèles dans l’administration : authentification, CRUD,
  représentation des objets et colonnes configurables.
- Comprendre l’évolution du schéma, les migrations correctives, la réversibilité
  et les conflits de migrations.

Le modèle relationnel actuel et les neuf migrations sont détaillés dans
[Architecture](architecture.md#modèles-de-données) ; les résultats du
laboratoire et des contrôles figurent dans
[Tests](testing.md#laboratoire-indépendant-des-migrations).

## Partie 4 — Développement d’une interface CRUD

| Étape | Principaux acquis |
| --- | --- |
| Read | QuerySet et instance, routes dynamiques/nommées, liens de détail, 404, relations dans les templates |
| Django Forms | GET/POST, formulaires liés/non liés, nettoyage, validation, action métier, CSRF, PRG |
| Create | ModelForm, sélection/exclusion des champs, valeurs par défaut, persistance et validation native/serveur |
| Update | Réutilisation des ModelForms avec `instance`, préremplissage, conservation des champs exclus, modification des associations |
| Delete | Confirmation GET, suppression POST, redirection, erreurs 403/404 et SET_NULL |

Le formulaire de contact a permis d’étudier une action métier sans écriture en
base : e-mail simulé puis redirection. La syntaxe multiligne de sa f-string est
compatible avec Python 3.12. La protection CSRF et la validation serveur
répondent à des objectifs différents. Les huit opérations CRUD sont désormais
disponibles dans l’interface personnalisée ; voir [CRUD](crud.md).

## Principaux apprentissages transversaux

### Architecture MVT et rendu

Le projet utilise le SSR : Django récupère les données, produit le HTML et
l’envoie au navigateur. Le CSR et la séparation API REST/frontend JavaScript ont
été abordés théoriquement, mais cette architecture n’est pas implémentée ici. La
mutualisation du gabarit commun applique le principe DRY.

### ORM et validation

Les exercices ont permis de distinguer collections et instances, ainsi que
résolution d’URL et existence des objets. Les définitions et règles de modèle
figurent dans [Architecture](architecture.md) ; les erreurs de consultation
et la résolution inverse sont détaillées dans [CRUD](crud.md).

L’exemple `band.listing_set.filter(sold=False)` illustre le filtrage d’une
relation inverse ; il n’est pas utilisé dans la vue actuelle. Les exemples
CASCADE et PROTECT étaient théoriques, SET_NULL a été expérimenté.

Les exercices distinguent trois niveaux : saisie et validation, persistance,
intégrité SQL. Voir [Architecture](architecture.md#champs-et-validateurs)
pour `null`, `blank` et `full_clean()`, et
[CRUD](crud.md#create--création) pour `save()` et `commit=False`.

### Requêtes HTTP et formulaires

Le cycle HTTP et les limites de PRG sont centralisés dans [CRUD](crud.md).
Une action métier peut déjà avoir eu lieu si la résolution de la
route de redirection échoue ensuite : le cas `NoReverseMatch` après
`send_mail()` a été étudié théoriquement, sans suppression de route.

Voir [CRUD](crud.md#mécanismes-transversaux) pour la référence technique commune
et les tableaux HTTP.

### Stratégies de migrations

Les commandes ci-dessous sont exprimées depuis `merchex/`, environnement
virtuel activé. Les exemples historiques ne sont pas à rejouer sur l’état final.

| Situation | Stratégie étudiée |
| --- | --- |
| Modification locale non désirée | Annulation ciblée |
| Modification déjà partagée | Migration corrective |
| Migrations divergentes compatibles | Migration de fusion |
| Migrations divergentes incompatibles | Résolution concertée adaptée |

**Annulation ciblée.** Dans l’état expérimental où 0006 était la dernière
migration appliquée, `python manage.py migrate listings 0005` (depuis `merchex/`)
la désappliquait sans supprimer son fichier.
`python manage.py showmigrations listings` distingue `[X]` appliquées et `[ ]`
non appliquées. Ce n’est pas une commande de démarrage à exécuter sur l’état
final.

Distinguer quatre états : définitions Python de `models.py`, fichiers/graphe
des migrations, historique appliqué et schéma physique SQL. L’annulation d’une
migration ne réécrit pas les modèles Python.

**Correction.** Une migration déjà partagée peut être corrigée par une nouvelle
migration : modifier le modèle puis `python manage.py makemigrations` et
`python manage.py migrate`. `makemigrations` compare le modèle à l’état décrit
par les migrations, pas directement au schéma SQL.

Dans le projet : `like_new` (BooleanField, default=False) a été ajouté par 0006,
désappliqué en ciblant 0005, retiré du modèle puis supprimé par 0007 ; 0006 et
0007 ont ensuite été appliquées successivement. Un exercice analogue, avec
contrôles finaux accompagnés, a ajouté puis supprimé `good_state` (BooleanField,
default=True) via 0008/0009. Les modèles finaux retrouvent l’état fonctionnel
après 0005.

Les migrations 0003/0004 ont initialisé certains champs des anciennes données
avec des valeurs ponctuelles. Le champ `type` des annonces historiques a
notamment reçu une chaîne vide ; cette valeur provisoire devra être remplacée
par une catégorie valide si les données historiques sont enrichies. La migration 0005 a laissé les références `band_id` à NULL. Ne
pas confondre ces données historiques avec les exemples de création sur une base
neuve, ni les modifier automatiquement.

**Réversibilité.** Annuler AddField supprime la colonne et ses valeurs.
Réappliquer la migration recrée la structure, pas les anciennes valeurs :
sauvegarde ou stratégie de conservation préalable indispensable. Ce comportement
est démontré dans le laboratoire indépendant.

**Conflits.** Des migrations issues d’un même ancêtre peuvent créer plusieurs
nœuds terminaux, même après une fusion Git sans conflit textuel. Ce n’est pas
simplement un problème de numérotation. Pour des opérations compatibles,
`python manage.py makemigrations --merge` peut créer une migration de fusion ;
dans le scénario testé, deux dépendances et une liste `operations` vide. Les
migrations précédentes portent les modifications de schéma ; `migrate` les
applique. L’option `--merge` ne garantit pas la compatibilité : examiner les
opérations avant confirmation.

Si deux migrations modifient un même champ de manière incompatible, convenir de
l’évolution souhaitée avec les autres développeurs. Des migrations exclusivement
locales, non publiées et non appliquées peuvent être remplacées par une
migration cohérente ; les migrations déjà appliquées ou partagées nécessitent
une stratégie adaptée. L’incompatibilité a été diagnostiquée sur du code, sans
application d’une migration incompatible.

Les résultats distincts et limites des expérimentations figurent dans
[Tests](testing.md#laboratoire-indépendant-des-migrations). Les erreurs et
solutions sont synthétisées dans [Dépannage](troubleshooting.md).

### Transactions et intégrité des données

L’atomicité permet de regrouper les écritures. Avec SQLite, une contrainte
ForeignKey peut être vérifiée au commit externe. Une exception de base doit être
traitée en dehors du bloc atomique concerné ; une transaction réussie n’est pas
une preuve de rollback. Les expériences effectivement réalisées et leurs limites
sont documentées dans [Tests](testing.md#transactions-et-nettoyage-des-données).

Un rollback ne restaure pas automatiquement les attributs des instances Python
en mémoire ; `refresh_from_db()` permet de recharger les valeurs persistées. Ce
dernier point relève de l’approfondissement théorique étudié, pas d’un rollback
provoqué pendant le nettoyage P4C4.

## Évolution de l’application

Le projet a d’abord présenté les groupes sur `/hello/` avec `hello.html`. Cette
route et ce template ont été remplacés volontairement par `/bands/` et
`band_list.html` lors de la mise en place de Read. Les listes et détails ont
ensuite été complétés par la navigation relationnelle, le formulaire de contact,
les formulaires Create/Update et les confirmations Delete. Les campagnes
historiques utilisant `/hello/` restent pertinentes pour leurs états antérieurs,
mais cette route n’est plus présentée comme disponible.

## Bonnes pratiques retenues

- Préserver les migrations et le code versionnés, isoler les secrets et la base
  locale.
- Mutualiser les mécanismes communs à Band et Listing ; utiliser des liens de
  documentation plutôt que recopier le code.
- Valider les données côté serveur, utiliser les routes nommées et distinguer
  validation, intégrité, CSRF et autorisation.
- Expérimenter les changements destructifs dans un laboratoire ou sur des objets
  temporaires identifiés ; conserver les preuves et limites.
- Séparer modifications fonctionnelles, style et documentation dans Git ; ne pas
  assimiler des vérifications manuelles à une suite automatisée.

## Limites et pistes d’amélioration

Les messages flash, la messagerie réelle, les contrôles d’accès spécifiques et
une couverture automatisée plus complète restent des pistes. Voir
[README](../README.md#limites-du-projet),
[CRUD](crud.md#limites-fonctionnelles) et [Tests](testing.md) pour les limites
précises, sans répéter les détails ici.

## Ressources officielles

Voir [les ressources du README](../README.md#ressources-officielles).
