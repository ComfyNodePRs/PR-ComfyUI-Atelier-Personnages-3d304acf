# Atelier Personnages dans ComfyUI

1. Redémarrez ComfyUI et actualisez l’interface après l’installation. Retrouvez les six nœuds dans **Atelier → Personnages**.
2. Glissez [00 · Fiche seule](workflows/00_Fiche_seule_sans_generation.json) sur le canevas puis cliquez sur **Exécuter**. La fiche et le prompt apparaissent sans modèle ni crédit.
3. Essayez [13 · Casting](workflows/13_Cadenas_Humain_Femme.json). Cliquez sur **Tirer au hasard sauf cadenas** pour varier les choix en gardant une femme humaine. Le bloc 06 permet de verrouiller aussi les textes que vous voulez garder.
4. Enregistrez votre workflow en JSON standard. Pour changer de moteur, téléchargez [l’archive complète avec le guide illustré](https://github.com/fdupas67/ComfyUI-Atelier-Personnages/releases/latest), décompressez-la hors de `custom_nodes`, puis ouvrez `Guide.html` dans votre navigateur. Inutile de réinstaller l’extension.

Les workflows API 04 à 06 envoient le prompt au fournisseur et peuvent débiter des crédits. Vérifiez les paramètres sur le nœud du moteur avant de lancer.

[Guide des six nœuds](https://github.com/fdupas67/ComfyUI-Atelier-Personnages/blob/main/docs/UTILISATION.md) · [Modèles et API](https://github.com/fdupas67/ComfyUI-Atelier-Personnages/blob/main/docs/MODELES.md) · [Galerie](https://github.com/fdupas67/ComfyUI-Atelier-Personnages/tree/main/galerie)
