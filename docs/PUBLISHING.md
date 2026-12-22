# Mise en ligne — `avenir-numerique/xpz12013-sdk`

Marche à suivre pour publier le dépôt sur GitHub, brancher la CI et publier les paquets.
Le dépôt local est prêt : branche **`main`**, 5 commits, build vert, tests verts, clients générés.

---

## 1. Créer le dépôt GitHub public

### Option A — avec GitHub CLI (le plus rapide)

`gh` n'est pas installé sur le poste. Installer puis s'authentifier (commandes **interactives** :
les lancer dans le terminal, par ex. via le préfixe `!` de Claude Code) :

```powershell
winget install --id GitHub.cli -e
gh auth login          # interactif : choisir GitHub.com + HTTPS + navigateur
```

Puis, depuis la racine du dépôt :

```powershell
gh repo create avenir-numerique/xpz12013-sdk --public --source . --remote origin `
  --description "SDK & implémentation de référence de la norme AFNOR XP Z12-013 (facturation électronique FR). Par Neotimo." `
  --push
```

> Remplacer `neotimo` par le nom exact de l'organisation GitHub cible si différent.

### Option B — sans gh (interface web + git)

1. Sur GitHub : **New repository** → propriétaire `neotimo`, nom `xpz12013-sdk`, **Public**,
   sans README/licence/gitignore (le dépôt en a déjà).
2. Lier et pousser :

```powershell
cd C:\Users\manu.HVB\source\repos\xpz12013-sdk
git remote add origin https://github.com/avenir-numerique/xpz12013-sdk.git
git push -u origin main
```

Au push, les workflows **CI** et **Generate clients** se déclenchent.

---

## 2. Secrets & environnement

### a) Environnement `sandbox` (tests d'intégration)

GitHub → **Settings → Environments → New environment** : `sandbox`.
Pour le bac à sable Neotimo, un seul secret suffit : `XPZ_API_KEY`, une clé `ak_test_…` (les tests
refusent toute autre clé). La commande demande la valeur sans l'afficher :

```powershell
gh secret set XPZ_API_KEY --env sandbox --repo Avenir-Numerique/xpz12013-sdk
```

Pour une autre plateforme, y ajouter plutôt ses accès OAuth2 :

| Secret | Valeur |
|--------|--------|
| `XPZ_FLOW_URL` | URL du Flow Service sandbox |
| `XPZ_DIRECTORY_URL` | URL du Directory Service sandbox |
| `XPZ_CLIENT_ID` | client_id OAuth2 sandbox |
| `XPZ_CLIENT_SECRET` | client_secret OAuth2 sandbox |
| `XPZ_TOKEN_URL` | endpoint token OAuth2 sandbox |

Tant qu'ils sont absents, le job d'intégration s'exécute mais les tests sont **skippés** (pas d'échec).

### b) Publication NuGet sans clé (Trusted Publishing)

Aucun secret à poser : `release.yml` échange un jeton GitHub contre une clé NuGet valable une heure.
Il s'appuie sur la règle [Trusted Publishing](https://www.nuget.org/account/trustedpublishing)
« xpz12013-sdk GitHub release » :

| Champ | Valeur |
|-------|--------|
| Package owner | `Avenir-Numerique` (doit être propriétaire des paquets) |
| Repository | `Avenir-Numerique/xpz12013-sdk` |
| Workflow | `release.yml` (ne pas renommer le fichier sans modifier la règle) |
| Droits | nouvelles versions de `Neotimo.XpZ12013.*` uniquement |

Avec gh :

```powershell
gh secret set XPZ_FLOW_URL --env sandbox --body "<url>"   # idem pour les autres XPZ_*
```

---

## 3. Première publication NuGet (sur tag)

Le workflow `release.yml` se déclenche sur un tag `v*` et publie les deux paquets
(`Neotimo.XpZ12013.Sdk` et `…​.DependencyInjection`) avec la version dérivée du tag.

```powershell
git tag v1.3.0          # version alignée sur la norme XP Z12-013
git push origin v1.3.0
```

Pour publier un tag existant (après un échec, par exemple), sans le déplacer :

```powershell
gh workflow run release.yml -f tag=v1.4.0
```

> **Versionnage** : le SDK est versionné sur la **version de norme couverte** (ici 1.3.0).
> Cette version introduit des ruptures d'API (webhooks aplatis, opérations webhook retirées,
> valeurs d'enum modifiées) malgré l'incrément mineur — voir `CHANGELOG.md` pour le guide de migration.

---

## 4. Vérifications post-déploiement

- [ ] Onglet **Actions** : CI verte (build + tests unitaires), Generate clients verte (pas de dérive).
- [ ] Job **Sandbox integration tests** : vert (si secrets posés) ou tests skippés (sinon).
- [ ] [nuget.org](https://www.nuget.org/packages/Neotimo.XpZ12013.Sdk) : paquets en ligne.
- [ ] Badges du README au vert.
- [ ] (Optionnel) **Settings → Branches** : protéger `main` (PR obligatoire + CI requise avant merge).

---

## 5. Publication des clients multi-langues

Le workflow `publish-clients.yml` publie les clients de `clients/`, à la version de leur génération.
Il se lance à la main, par registre, ou pour les trois sur un tag `clients-v*` :

```powershell
gh workflow run publish-clients.yml -f target=maven   # ou npm, pypi, all
```

| Registre | Paquets | Accès |
|----------|---------|-------|
| GitHub Packages (Maven) | `fr.neotimo:xpz12013-flow`, `fr.neotimo:xpz12013-directory` | `GITHUB_TOKEN`, rien à configurer |
| PyPI | `neotimo-xpz12013-flow`, `neotimo-xpz12013-directory` | Trusted Publishing |
| npm | `@neotimo/xpz12013-flow`, `@neotimo/xpz12013-directory` | Trusted Publishing |

### PyPI

Avant la première publication, déclarer un « pending publisher » par paquet sur
<https://pypi.org/manage/account/publishing/>. Il crée le projet au premier envoi :

| Champ | Flow | Directory |
|-------|------|-----------|
| PyPI project name | `neotimo-xpz12013-flow` | `neotimo-xpz12013-directory` |
| Owner / Repository | `Avenir-Numerique` / `xpz12013-sdk` | idem |
| Workflow name | `publish-clients.yml` | idem |
| Environment name | `pypi-flow` | `pypi-directory` |

### npm

La règle se crée dans les réglages d'un paquet existant : la première version se publie donc à la main,
avec un compte membre de l'organisation npm `neotimo` :

```powershell
npm login
cd clients/typescript/flow        # puis clients/typescript/directory
npm install
npm publish --access public
```

Ensuite, sur npmjs.com, dans **Settings → Trusted Publisher** de chaque paquet : GitHub Actions,
`Avenir-Numerique` / `xpz12013-sdk`, workflow `publish-clients.yml`, action `npm publish` autorisée. npm
supprime une règle qui n'a pas servi sous 2 jours : la créer juste avant la publication suivante.
