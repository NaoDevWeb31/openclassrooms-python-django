# Dépannage et solutions techniques

[Retour au README principal](../README.md)

Les solutions ci-dessous synthétisent les incidents réellement rencontrés. Une
cause probable n’est pas présentée comme démontrée ; les exemples de commandes
s’exécutent depuis la racine sauf mention contraire.

## Environnement Python

### Interpréteur incorrect ou environnement virtuel

Symptôme possible : VS Code ou le terminal utilise un Python différent de celui
de `.venv`. Vérifier l’activation (Windows : `source .venv/Scripts/activate` ;
macOS : `source .venv/bin/activate`), la version et l’exécutable :

```bash
python --version
python -c "import sys; print(sys.executable); print(sys.prefix != sys.base_prefix)"
python -m django --version
python -m pip check
```

Sélectionner l’interpréteur `.venv` dans VS Code. L’environnement virtuel reste
propre à chaque ordinateur ; ne pas copier un venv Windows sur Mac. Voir
[Installation](installation.md).

### Difficultés d’installation sur macOS

Lors de la migration ARM64, une installation Homebrew historique sous
`/usr/local` et l’absence d’installation ARM64 standard sous `/opt/homebrew` ont
été constatées. Des difficultés liées à pkgconf, au compilateur et à la
compatibilité macOS ont conduit à interrompre l’installation proposée. Cause
système détaillée non complètement investiguée.

Solution retenue : uv pour obtenir Python 3.12 et créer `.venv`, sans modifier
le Python global. L’installation et les contrôles Django ont réussi. La
maintenance générale Homebrew est hors périmètre ; voir
[la procédure uv](installation.md#macos-arm64--alternative-uv-validée).

## Django

### Dépendances, migrations et configuration locale

Vérifier l’environnement virtuel, les dépendances, `.env` et les contrôles de
migrations décrits dans [Tests](testing.md#contrôles-de-lenvironnement). Ne pas
afficher la clé secrète. Sur une installation neuve, appliquer les migrations
disponibles ; sur une base existante, ne pas réinitialiser sans diagnostic.

### Erreurs de validation et de persistance

| Symptôme | Cause observée | Solution / contrôle |
| --- | --- | --- |
| OperationalError | Colonne SQLite inexistante | Générer et appliquer la migration adaptée |
| IntegrityError (NOT NULL) | Champ obligatoire non renseigné | Renseigner le champ et vérifier la contrainte |
| ValidationError | Référence Band inexistante détectée par `full_clean()` | Corriger la référence avant toute écriture |
| IntegrityError (`FOREIGN KEY constraint failed`) | Référence invalide, contrainte SQL | Intercepter hors du bloc atomique, vérifier le rollback et l’absence de persistance |
| CommandError: Conflicting migrations detected; multiple leaf nodes in the migration graph | Plusieurs nœuds terminaux du graphe Django | Examiner les opérations ; fusion si compatibles, résolution concertée sinon |

Voir [Notes pédagogiques](learning-notes.md#stratégies-de-migrations) pour les
stratégies et [Tests](testing.md#transactions-et-nettoyage-des-données) pour le
rollback démontré. Une migration réversible peut supprimer des valeurs ; prévoir
une sauvegarde avant une opération potentiellement destructive.

### Erreurs HTTP et résolution inverse

En cas de 500 sur une ressource absente, contrôler l’utilisation de
`get_object_or_404()`. En cas de NoReverseMatch, vérifier le nom de route et
ses arguments. Le tableau des statuts et les exemples sont centralisés dans
[CRUD](crud.md#gestion-des-erreurs-http-et-résolution-inverse).

La racine `/` et `favicon.ico` ont retourné 404 dans les états testés sans
route/ressource correspondante ; cela ne démontre pas une défaillance des pages
applicatives.

## VS Code et outils de qualité

### Configuration versionnée

| Outil | Convention |
| --- | --- |
| Black Formatter | Formateur Python, `useBundled` |
| Flake8 | Lint Python, `useBundled` |
| Longueur de ligne | 79 caractères pour Black et Flake8 |
| Cible Python de Black | py312 |
| Prettier | Formateur CSS et Markdown |
| Formatage automatique | À l’enregistrement et pendant la saisie désactivé pour Python, HTML, CSS, Markdown |
| axe-linter | Règles maintenues, pas de désactivation globale |

Fichiers de référence : [`.flake8`](../.flake8),
[`pyproject.toml`](../pyproject.toml),
[`.vscode/settings.json`](../.vscode/settings.json) et
[`.vscode/extensions.json`](../.vscode/extensions.json).

```ini
[flake8]
max-line-length = 79
extend-ignore = E203
extend-exclude = .venv
```

```toml
[tool.black]
line-length = 79
target-version = ["py312"]
```

E203 est ignoré de manière ciblée pour la compatibilité avec Black. Black
utilise 79 comme objectif et peut exceptionnellement dépasser cette limite ;
E501 ne signifie pas automatiquement une mauvaise configuration. Les extensions
recommandées comprennent Python, Pylance, Black Formatter, Flake8, Prettier et
axe-linter ; les recommandations ne garantissent pas leur installation ni des
versions identiques.

### Diagnostic Flake8 et dette de formatage

Un E501 (83 caractères pour une limite de 79) dans `urls.py` a été corrigé dans
un commit de style indépendant, sans modifier les routes. Les vérifications
Windows après P4C5 n’ont détecté aucune violation Flake8 dans `views.py` et
`urls.py`. Black était conforme sur `urls.py` mais proposait des changements
sur treize fonctions de `views.py` (principalement guillemets et appels render).
Cette dette est non bloquante et n’a pas été corrigée dans le commit
fonctionnel.

Versions embarquées observées sous Windows : Black Formatter et Flake8
extensions 2026.8.0, Python 2026.14.0, Python Environments 1.46.0 ; Black
26.5.1, Flake8 7.3.0, McCabe 0.7.0, pycodestyle 2.14.0, Pyflakes 3.4.0. Black et
Flake8 n’étaient pas installés comme modules dans `.venv` Windows. L’utilisation
directe des bibliothèques embarquées via un PYTHONPATH temporaire a été validée,
mais leurs chemins dépendent du poste et les versions ne sont pas verrouillées
entre les ordinateurs. Ne pas supposer que `python -m black` ou
`python -m flake8` fonctionne dans le venv sans installation correspondante.

Une modification locale de configuration VS Code Windows liée à Python
Environments n’a pas été publiée ; elle ne doit pas être reproduite
automatiquement sur Mac. L’audit statique du commit 20 confirme l’absence de
`python-envs.pythonProjects` et de clés axe-linter dans la configuration
versionnée. Les réglages Black, Flake8 et formateurs ci-dessus sont confirmés ;
les versions d’extensions installées sur Mac ne sont pas vérifiées. Ne pas reformater massivement le projet au cours d’un
changement documentaire.

### Templates Django et axe-linter

Quatre signalements statiques `list` ont été relevés dans band_detail,
band_list, listing_detail et listing_list. Les inspections DOM et Axe DevTools
sur les quatre pages rendues n’ont pas reproduit les violations `list` et
`listitem` dans les états testés : voir
[Tests](testing.md#vérifications-daccessibilité).

Hypothèse : interprétation du langage de templates Django avant rendu ; cause
interne exacte non démontrée. Ne pas désactiver globalement axe-linter ou la
règle `list`, ni modifier les templates uniquement pour faire disparaître ces
alertes. Vérifier le HTML effectivement rendu ; éviter un formatage Prettier des
templates Django tant que sa compatibilité n’est pas démontrée. Tous les états
dynamiques n’ont pas été couverts.

## Git et synchronisation

Avant une récupération entre postes, vérifier la branche, le working tree et les
divergences ; utiliser `git pull --ff-only` si la situation le permet. Voir
[Installation](installation.md#synchronisation-entre-windows-et-macos). Un fichier ignoré et une modification non commitée d’un fichier suivi sont
deux situations distinctes : aucun des deux ne suit automatiquement le code
publié. Ne pas exposer les
fichiers sensibles, ne pas forcer une réinitialisation pour éliminer un simple
écart local.

## Scripts et données de test

### Collages multilignes et scripts Python externes

Des collages heredoc ont introduit des fragments dupliqués ou laissé Bash en
attente (`>`), sur Windows puis macOS. Une tentative de nettoyage P4C4 a échoué
à la compilation avant toute suppression. Le terminal Mac a été récupéré par
Ctrl+C, puis contrôle du répertoire, du commit et du working tree ; la cause
exacte du collage corrompu n’a pas été déterminée.

Pour un script complexe, préférer un fichier externe au repository, vérifier sa
syntaxe puis l’exécuter via `shell -c` plutôt que la redirection interactive du
fichier. Exemple avec un fichier externe nommé `script.py`, à vérifier avant
toute exécution :

```bash
python -c "from pathlib import Path; p = Path('../script.py'); compile(p.read_text(encoding='utf-8'), str(p), 'exec'); print('Syntaxe Python valide')"
```

```bash
python merchex/manage.py shell -c "from pathlib import Path; p = Path('../script.py'); exec(compile(p.read_text(encoding='utf-8'), str(p), 'exec'))"
```

Pendant P4C5, la redirection interactive d’un script avec bloc `with` avait
conduit à une préparation partielle : Band temporaire créé, Listing absent.
Après contrôle de l’état réel, seule l’annonce manquante a été créée. La méthode
`shell -c` ci-dessus a été validée. Ne pas réexécuter automatiquement un script
susceptible de créer des doublons ou de supprimer des données. Compilation seule
ne prouve pas l’innocuité d’un script.

Un avertissement Bash `child setpgid ... Operation not permitted` a également
été observé lors de P4C4 sans empêcher une compilation réussie ; cause non
confirmée. Ne pas interpréter cet avertissement isolé comme un échec de Django.

### Transactions et nettoyage

Vérifier les noms, identifiants, relations et attributs historiques en lecture
seule avant une suppression ; n’utiliser que des objets temporaires identifiés.
Les transactions et assertions permettent un nettoyage ciblé. Vérifier l’état
final et ne pas assimiler un nettoyage réussi à un rollback démontré. Voir
[Tests](testing.md). Les scripts externes et sauvegardes ne sont pas publiés
avec le projet.

## Documentation Markdown

Un script de mise à jour README s’est arrêté sur un marqueur non unique, puis
sur un marqueur absent ; une troisième version a utilisé une prévisualisation,
23 remplacements et une sauvegarde externe avant application. Éviter les
remplacements globaux non contrôlés.

Lors de P4C4, la prévisualisation (115 172 octets) et le README final (116 199
octets) différaient de 1 027 octets : quatre tableaux concernés, modifications
d’espacement/alignement. CRLF et BOM n’expliquaient pas la différence. Prettier
est une hypothèse, non une cause prouvée. Le contrôle visuel et
`git diff --check` étaient conformes.

Pour toute redistribution documentaire : conserver une sauvegarde externe non
écrasée et le commit source, préparer les fichiers hors repository, vérifier les
informations transférées, les liens, le volume en lignes/octets et le diff avant
indexation. Éviter le formatage involontaire ; vérifier les changements après
enregistrement.

## Problèmes connus et limites

La dette Black, la maintenance Homebrew, la cause interne des signalements
axe-linter et les contrôles non exhaustifs des états dynamiques restent des
points ouverts ou facultatifs. Les limites fonctionnelles et de couverture sont
documentées dans [CRUD](crud.md#limites-fonctionnelles) et [Tests](testing.md),
sans prétendre à une validation de production.

## Ressources complémentaires

- [Installation](installation.md)
- [Architecture](architecture.md)
- [Tests et vérifications](testing.md)
