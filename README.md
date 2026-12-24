# Mint Player — confidentialité

Avec [uv](https://docs.astral.sh/uv/), lancer à la racine du dépôt :

```sh
uv run --locked build.py
```

Ouvrir `dist/index.html` dans un navigateur. Seul le contenu de `dist/` est destiné à la publication. La page française est `index.html`, les autres pages sont `en.html` et `es.html`. La navigation fonctionne sans JavaScript, y compris en local.

## Modifier les textes

- `content/<langue>/mintPlayer.md` : politique de Mint Player, toujours affichée en premier.
- `content/<langue>/<identifiant>.md` : résumé des échanges avec le fournisseur correspondant à la clé JSON.
- `content/<langue>/labels.json` : libellés de navigation et titres des groupes.
- `shared/privacy_policies.json` : noms, liens et ordre des fournisseurs. Le type `website` indique une page d’accueil. Les autres liens désignent des politiques de confidentialité.

Pour proposer une nouvelle langue sur le site, dupliquer un dossier de `content/`, le renommer avec son code de langue et traduire son contenu. Relancer le générateur. Une traduction manquante ou vide interrompt la génération.

## Avant publication

Compléter l’identité et le contact de l’éditeur, vérifier les textes, les bases légales, les durées de conservation, les transferts éventuels et les pratiques de l’hébergeur. Actualiser les dates et retirer les mentions de brouillon dans chaque langue. Une fois l’adresse publique connue, renseigner `mintPlayer.url` et retirer `mintPlayer.status` dans le JSON, puis reconstruire l’application.
