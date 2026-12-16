# Portique Mobile 3.1 — version Android

Portique Mobile reprend **le même moteur de calcul** que Portique pour Windows (MEF, méthodes du CDS,
exercices de MEF résolus, élasticité plane, formulaire, validation, note de calcul PDF au canevas ENSPY).
Le code Python du logiciel est exécuté **sur le téléphone** par Pyodide (Python compilé en WebAssembly) :
aucune connexion Internet n'est nécessaire et aucun calcul n'est envoyé sur un serveur.

Projet intégrateur CDS/MEF — ENSPY, Département de Génie Civil, 4GC, groupe 13.
Enseignants : Dr-Ing. PETTANG NANA Joyce (CDS) · Pr LEZIN SEBA (MEF).
Développeur de l'application : **BELLA EKANI Arthur**.

## Ce que contient ce dossier

| Élément | Rôle |
|---|---|
| `www/` | L'application (HTML, CSS, JavaScript), Pyodide et le moteur `py/portique.zip` |
| `android/` | Projet Android Studio prêt à compiler (Capacitor 7) |
| `construire-apk.bat` | Construit l'APK sous Windows (Node.js + Android Studio) |
| `construire-apk.sh` | Idem sous Linux / macOS |
| `.github/workflows/apk.yml` | Construit l'APK **dans le nuage** avec GitHub Actions (rien à installer) |
| `essayer-dans-le-navigateur.bat` | Ouvre l'application dans le navigateur du PC (et des téléphones du même Wi-Fi) |
| `preparer.py` | Réempaquette le moteur Python après une modification du logiciel de bureau |

## Obtenir l'APK : trois possibilités

### 1. Dans le nuage, sans rien installer (recommandé)
1. Créez un compte sur github.com puis un dépôt (par exemple `portique-mobile`).
2. Déposez-y **le contenu** de ce dossier `mobile` (glisser-déposer dans « Add file › Upload files »,
   y compris le dossier caché `.github`). Le dossier `node_modules` n'est pas nécessaire.
3. Onglet **Actions** : le flux « APK Portique » démarre (sinon « Run workflow »).
4. Au bout de 10 minutes environ, ouvrez la page **Releases** du dépôt (colonne de droite) : `Portique-3.1.apk`
   s'y télécharge directement depuis le téléphone. Il est aussi dans l'artefact **Portique-APK** de l'exécution.

Procédure illustrée, clic par clic : `Procedure_APK_Android.pdf` (dans ce dossier et dans `docs/`).

### 2. Sur votre ordinateur Windows
1. Installez **Node.js 20** ou plus récent (nodejs.org) et **Android Studio** (developer.android.com/studio) ;
   ouvrez Android Studio une fois pour qu'il installe le SDK.
2. Double-cliquez sur `construire-apk.bat`. L'APK `Portique-3.1.apk` apparaît dans ce dossier.
   Vous pouvez aussi ouvrir le dossier `android` dans Android Studio et faire *Build › Build APK(s)*.

### 3. Sans APK : application web installable
`essayer-dans-le-navigateur.bat` lance l'application sur le PC (http://localhost:8080). Hébergée sur un
site en HTTPS (GitHub Pages, par exemple), elle s'installe sur Android par « Ajouter à l'écran d'accueil »
et fonctionne ensuite hors connexion.

## Installer l'APK sur un téléphone
1. Copiez `Portique-3.1.apk` sur le téléphone (câble USB, WhatsApp, Google Drive, Bluetooth).
2. Ouvrez le fichier ; Android demande d'autoriser l'installation depuis cette source : acceptez.
3. L'icône **Portique** (logo de l'ENSPY) apparaît. Le premier démarrage prend quelques secondes
   (chargement de Python), les suivants sont plus rapides.

Android 7.0 ou plus récent, environ 60 Mo d'espace libre.

## Utilisation
Barre du bas : **Exemples** (42 structures, recherche), **Modèle** (dessin au doigt : nœud, barre, appui,
force, charge, gomme ; tableaux modifiables), **Résultats** (charges, déformée, N, V, M, réactions ; tableaux),
**CDS** (comparaison CDS ↔ MEF, équilibre, forces, trois moments, déplacements, Cross, rédigés pas à pas),
**MEF** (12 exercices résolus, élasticité plane CST/Q4, formulaire, validation), **Note** (opérateur,
signature au doigt, note PDF). En haut : annuler ↶, rétablir ↷, thème clair/sombre, calculer ▶.

## Mettre à jour le moteur
Après une modification de `portique/` dans le logiciel de bureau : `python preparer.py`, puis reconstruisez l'APK.
