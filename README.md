# Mint Player — confidentialité

Avec [uv](https://docs.astral.sh/uv/), lancer à la racine du dépôt :

```sh
uv run --locked build.py
```

Ouvrir `dist/index.html` dans un navigateur. Seul le contenu de `dist/` est destiné à la publication. Le français utilise `index.html`, les 20 autres langues `<code>.html`. La navigation fonctionne sans JavaScript, y compris en local. L’arabe et l’hébreu se lisent de droite à gauche.

## Modifier les textes

- `content/<langue>/mintPlayer.md` : politique de Mint Player, toujours affichée en premier.
- `content/<langue>/<identifiant>.md` : résumé des échanges avec le fournisseur correspondant à la clé JSON.
- `content/<langue>/labels.json` : libellés de navigation et titres des groupes.
- `shared/privacy_policies.json` : noms, liens et ordre des fournisseurs. Le type `website` indique une page d’accueil. Les autres liens désignent des politiques de confidentialité.

Pour ajouter une langue, dupliquer un dossier de `content/`, le renommer avec son code de langue et traduire son contenu ainsi que la notice de `hosting.json`. Relancer le générateur. Une traduction manquante ou vide interrompt la génération.

## Avant publication

Vérifier que l’assistance sur chaque fiche de boutique reçoit les questions de confidentialité. Revoir les traitements, les durées, les transferts et les pratiques des fournisseurs et de l’hébergeur. Actualiser les dates et vérifier les liens dans les 21 langues.

Un push sur `main` déclenche le workflow Pages pour <https://ahciccio.github.io/mint-player-privacy/>. Vérifier le déploiement avant de livrer l’application. Gradle intègre le JSON du sous-module à la compilation. Les codes QR du lecteur utilisent la racine en français et `<code>.html` pour les autres langues.
