# Atelier Personnages pour ComfyUI

![Un explorateur parisien, une elfe et une aviatrice](assets/banner.jpg)

Créez la fiche d’un personnage en français et préparez son prompt en anglais. Gardez son visage, essayez une autre tenue ou tirez au hasard les détails qui vous manquent. **Le premier essai fonctionne sans modèle, sans compte et sans crédit.**

[Télécharger la version complète 0.4.2](https://github.com/fdupas67/ComfyUI-Atelier-Personnages/releases/download/v0.4.2/Atelier_Personnages_v0.4.2.zip) · [Exemples](#exemples) · [Guide des six nœuds](docs/UTILISATION.md) · [Modèles et API](docs/MODELES.md) · [Tous les workflows](workflows/)

## Installation avec ComfyUI Manager

Recherchez **Atelier Personnages** par **fdupas67** dans le gestionnaire. Si la version est disponible, cliquez sur **Install**, redémarrez ComfyUI puis actualisez l’interface. [Voir la fiche sur le registre](https://registry.comfy.org/nodes/atelier-personnages).

Le pack du Manager contient les six nœuds, les 18 workflows et un [guide de démarrage](DEMARRER.md). Pour profiter du guide interactif et de la galerie, décompressez l’archive complète dans un dossier de votre choix, hors de `custom_nodes`. Une seule installation de l’extension suffit.

## Installation depuis GitHub

1. Cliquez sur **Code → Download ZIP**. Décompressez l’archive et renommez le dossier qui contient `__init__.py` en `Atelier_Personnages`.
2. Placez ce dossier dans le répertoire `custom_nodes` de votre installation ComfyUI. Vous devez obtenir `custom_nodes/Atelier_Personnages/__init__.py` et `custom_nodes/Atelier_Personnages/js/atelier.js`. L’extension n’ajoute aucune dépendance Python.
3. Redémarrez ComfyUI et actualisez l’interface. Les six nœuds apparaissent dans **Atelier → Personnages**.

Pour une mise à jour, sauvegardez vos workflows personnels et remplacez les fichiers de l’extension dans le même dossier. Évitez de conserver deux installations actives.

## Premier essai

1. Glissez [00 · Fiche seule](workflows/00_Fiche_seule_sans_generation.json) depuis le dossier décompressé sur le canevas. Cliquez sur **Exécuter** (*Run*). Les deux aperçus affichent la fiche d’Alix et son prompt.
2. Dans le **bloc 05**, remplacez le style cinématographique par **Manga (N&B)**. Exécutez à nouveau et comparez les deux descriptions.
3. Pour obtenir une image, suivez le [passage de la fiche au rendu](#passer-de-la-fiche-au-rendu).

| Cinéma | Manga | Art nouveau |
|:---:|:---:|:---:|
| ![Alix en portrait réaliste](galerie/01.png) | ![Alix en manga noir et blanc](galerie/07.png) | ![Alix en affiche Art nouveau](galerie/22.png) |

Ces trois rendus de la même fiche ont été obtenus avec Z-Image Turbo. Les [22 styles](galerie/) sont aussi visibles dans le guide hors ligne.

## Exemples

Les six fichiers de ce tableau produisent du texte uniquement. Les illustrations qui suivent ont été générées séparément.

| Fiche à ouvrir | Essai proposé |
|---|---|
| [00 · Alix à Paris en 1905](workflows/00_Fiche_seule_sans_generation.json) | Comparez plusieurs styles en gardant la même identité. |
| [13 · Casting avec deux cadenas](workflows/13_Cadenas_Humain_Femme.json) | Conservez « Humain » et « Femme » puis variez le reste. |
| [14 · Orme, archer elfe](workflows/14_Orme_En_pied.json) | Passez de la forêt aux montagnes et conservez la silhouette en pied. |
| [15 · Alix sous quatre angles](workflows/15_Alix_Quatre_vues.json) | Demandez les vues de face, de trois quarts, de profil et de dos. |
| [16 · Alix, six expressions](workflows/16_Alix_Six_expressions.json) | Préparez six portraits dans une grille de trois colonnes. |
| [17 · Jenny, aviatrice en 1928](workflows/17_Jenny_Aviatrice_9x16.json) | Testez une composition verticale 9:16 avec six paramètres verrouillés. |

| Quatre vues · [Rendu local 10](workflows/10_Planche_personnage.json) | Six expressions · [Rendu local 11](workflows/11_Planche_expressions.json) |
|:---:|:---:|
| ![Alix en quatre vues](galerie/planche10.png) | ![Six expressions d’Alix](galerie/planche11.png) |

### Garder une femme humaine et varier le reste

Ouvrez la fiche **13** et cliquez sur **06 → Tirer au hasard sauf cadenas**. Le type et le genre sont déjà verrouillés. Pour conserver aussi le nom, saisissez-le dans **05 → personnage**, ouvrez **06 → Gérer les cadenas**, fermez le cadenas de **Personnage** puis validez.

Un tirage efface les textes non protégés. **Annuler la dernière action** restaure le dernier état disponible. Enregistrez le workflow en JSON standard pour retrouver vos cadenas.

## Passer de la fiche au rendu

1. Enregistrez votre fiche modifiée au format **workflow JSON standard** dans ComfyUI.
2. Ouvrez [Guide.html](Guide.html) **depuis le dossier décompressé** dans un navigateur. Sur GitHub, le lien affiche le fichier source. Le guide interactif fonctionne hors ligne.
3. Dans **Choisir le moteur**, choisissez **Importer mon JSON…**, puis sélectionnez votre fichier. Pour partir directement d’un exemple, sélectionnez son nom.
4. Choisissez une destination puis **Télécharger le workflow**. Glissez le nouveau JSON sur le canevas. Les réglages de l’image viennent du moteur choisi. Les critères et les cadenas viennent de votre fiche.

| Vous souhaitez… | Workflow de départ |
|---|---|
| Un rendu local | [Z-Image Turbo](workflows/01_Local_Z_Image_Turbo.json) · [Qwen Image 2.1](workflows/02_Local_Qwen_Image_21.json) · [MiniMax H3 Image](workflows/03_Local_MiniMax_H3_Image.json) · [FLUX.2 Klein Base 9B](workflows/12_Local_FLUX2_Klein_Base_9B.json) |
| Un service en ligne payant | [GPT-Image 2.6 Sunburst](workflows/04_API_GPT_Image_26_Sunburst.json) · [Nano Banana 3](workflows/05_API_Nano_Banana_3.json) · [Seedream 5.0 Pro](workflows/06_API_Seedream_50_Pro.json) |

**Exemple avec Jenny.** Dans le guide, choisissez Jenny et Nano Banana 3. Ouvrez le JSON dans ComfyUI, réglez la résolution sur **2K** puis cliquez sur **05 → Appliquer le format à l’API**. Vérifiez que le moteur indique **9:16**. Avec GPT-Image, vérifiez **1152 × 2048**. Le [guide des modèles](docs/MODELES.md) détaille les réglages et les fichiers à installer.

> Les workflows API transmettent le prompt au fournisseur et peuvent débiter des crédits à l’exécution. Vérifiez le prix, la quantité et le mode d’exécution avant de lancer. Les modèles et les crédits ne sont pas fournis.

## En cas de difficulté

- **Nœuds orange ou champs UNKNOWN** — Vérifiez que le dossier contient directement `__init__.py`, `vestiaire.py` et `js/atelier.js`. Redémarrez le serveur puis actualisez l’interface.
- **Menus visibles, cadenas absents** — Vérifiez le fichier JavaScript de la version installée. Le bouton se trouve sur le bloc 06.
- **La fiche fonctionne mais le rendu échoue** — Vérifiez les [trois fichiers du moteur local ou la connexion API](docs/MODELES.md). La fiche 00 permet d’isoler le problème.
- **Aperçu inchangé** — Les panneaux affichent la dernière exécution. Utilisez une fiche de texte pour actualiser les aperçus sans frais.

[Réglages avancés, planches et tests](docs/UTILISATION.md) · [Guide interactif à ouvrir en local](Guide.html)

## Licence

Le code, les workflows et le texte du guide sont sous [licence MIT](LICENSE). La bannière, l’icône et les illustrations sont régies par les [conditions de redistribution des visuels](VISUELS.md).
