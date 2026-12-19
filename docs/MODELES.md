[← Accueil](../README.md) · [Guide des six nœuds](UTILISATION.md)

# Choisir son générateur

Commencez par [00 · Fiche seule](../workflows/00_Fiche_seule_sans_generation.json) pour vérifier vos réglages. Vous pouvez ensuite ouvrir l’un des workflows ci-dessous pour essayer le portrait d’Alix. Pour conserver votre propre personnage, utilisez le sélecteur de [Guide.html](../Guide.html) depuis le dossier décompressé.

| Workflow | Utilisation |
|---|---|
| [04 · GPT-Image 2.6 Sunburst](../workflows/04_API_GPT_Image_26_Sunburst.json) | API payante. Un rendu par défaut. Ajuster la qualité et le format dans le nœud OpenAI. |
| [05 · Nano Banana 3](../workflows/05_API_Nano_Banana_3.json) | API payante. Choisir la résolution et le ratio dans le nœud Gemini Nano Banana 3. |
| [06 · Seedream 5.0 Pro](../workflows/06_API_Seedream_50_Pro.json) | API payante. Choisir le format dans le nœud ByteDance. |
| [03 · MiniMax H3 Image](../workflows/03_Local_MiniMax_H3_Image.json) | Local, modèle lourd. Réduire le format si nécessaire. |
| [02 · Qwen Image 2.1](../workflows/02_Local_Qwen_Image_21.json) | Local, version standard à 25 étapes. |
| [12 · FLUX.2 Klein Base 9B](../workflows/12_Local_FLUX2_Klein_Base_9B.json) | Local, version Base à 20 étapes. |
| [01 · Z-Image Turbo](../workflows/01_Local_Z_Image_Turbo.json) | Local, essai rapide à 8 étapes. |
| [09 · Z-Image sans extension](../workflows/09_Sans_extension_Z_Image.json) | Local, un champ texte. Y coller le prompt pour partager un projet sans les menus. |

**Coût et données.** Les workflows 04 à 06 transmettent le prompt au service externe lors de l’exécution et peuvent consommer des crédits. Vérifier le prix affiché et le nombre d’images avant de lancer. Les trois graphes utilisent les [nœuds partenaires de ComfyUI](https://docs.comfy.org/tutorials/partner-nodes/overview). Ne pas y saisir de renseignements privés. Les sorties locales et les JSON enregistrés peuvent contenir les réglages et les champs libres.


## Trois réglages à vérifier pour une API

Les exemples ci-dessous partent de la fiche [Jenny en 9:16](../workflows/17_Jenny_Aviatrice_9x16.json). Dans le guide hors ligne, choisissez Jenny comme source et le moteur souhaité comme destination. Téléchargez le JSON, puis ouvrez-le dans ComfyUI. Connectez-vous à votre compte ComfyUI pour l’API et vérifiez le solde avant le rendu.

| Workflow | Réglage du moteur | Après **05 → Appliquer le format à l’API** |
|---|---|---|
| 04 · GPT-Image 2.6 Sunburst | Sélectionnez le modèle Sunburst. Pour un premier essai, gardez une image et la qualité `low`. | Le champ `size` indique `1152x2048`. |
| 05 · Nano Banana 3 | Choisissez `2K` dans `resolution`. Le workflow d’origine démarre en `1K`. | `aspect_ratio` passe à `9:16`, la résolution reste en `2K`. |
| 06 · Seedream 5.0 Pro | Choisissez une gamme de résolution, par exemple `1K`. | Vérifiez que le préréglage indique `9:16` dans cette gamme. |

Le bouton copie le format une fois et ne lance pas de génération. Si le format est refusé, le réglage du moteur reste en place. Pour les planches horizontales, privilégiez 16:9 ou 3:2. Les paramètres et tarifs des services peuvent évoluer.

## Comparer les moteurs locaux

| Z-Image Turbo | Qwen Image 2.1 | MiniMax H3 Image | FLUX.2 Klein |
|:---:|:---:|:---:|:---:|
| ![Alix avec Z-Image](../galerie/Z_Image.png) | ![Alix avec Qwen](../galerie/Qwen.png) | ![Alix avec MiniMax](../galerie/MiniMax.png) | ![Alix avec FLUX](../galerie/Flux2_Klein_9B.png) |
| 8 étapes | 25 étapes | 6 étapes | 20 étapes |
| 896 × 1120 | 896 × 1120 | 1536 × 1920 | 896 × 1120 |

Les images sont issues de nos essais locaux. Les dimensions et le nombre d’étapes correspondent aux exemples fournis. Ces rendus illustrent des différences de style et de visage. Une même fiche ne garantit pas une identité visuelle identique d’un moteur à l’autre.

## Installer les fichiers

1. Choisissez **un seul moteur** pour commencer. Les liens ci-dessous ouvrent les pages des fichiers sur Hugging Face. Consultez les conditions d’accès et la licence de chaque dépôt avant de télécharger.
2. Placez chaque fichier dans le dossier indiqué sous `ComfyUI/models/`, sans le renommer. Si vos modèles se trouvent déjà dans un autre dossier configuré dans ComfyUI, sélectionnez-les dans les chargeurs.
3. Actualisez la liste des modèles ou redémarrez ComfyUI. Vérifiez les sélections **Modèle**, **Encodeur** et **VAE** dans le workflow puis exécutez.

### [Z-Image Turbo](../workflows/01_Local_Z_Image_Turbo.json)

- [z_image_turbo_bf16.safetensors](https://huggingface.co/Comfy-Org/z_image_turbo/blob/main/split_files/diffusion_models/z_image_turbo_bf16.safetensors) → `models/diffusion_models/`
- [qwen_3_4b.safetensors](https://huggingface.co/Comfy-Org/z_image_turbo/blob/main/split_files/text_encoders/qwen_3_4b.safetensors) → `models/text_encoders/`
- [ae.safetensors](https://huggingface.co/Comfy-Org/z_image_turbo/blob/main/split_files/vae/ae.safetensors) → `models/vae/`

### [Qwen Image 2.1](../workflows/02_Local_Qwen_Image_21.json)

- [qwen_image_2.1_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/Qwen-Image-2.1/blob/main/diffusion_models/qwen_image_2.1_int8_convrot.safetensors) → `models/diffusion_models/`
- [qwen3vl_8b_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/Qwen-Image-2.1/blob/main/text_encoders/qwen3vl_8b_int8_convrot.safetensors) → `models/text_encoders/`
- [qwen_image_2.1_vae_bf16.safetensors](https://huggingface.co/Comfy-Org/Qwen-Image-2.1/blob/main/vae/qwen_image_2.1_vae_bf16.safetensors) → `models/vae/`

### [MiniMax H3 Image](../workflows/03_Local_MiniMax_H3_Image.json)

- [minimax_h3_image_pruned_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3-Image/blob/main/diffusion_models/minimax_h3_image_pruned_int8_convrot.safetensors) → `models/diffusion_models/`
- [qwen3vl_32b_minimax_h3_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3/blob/main/text_encoders/qwen3vl_32b_minimax_h3_int8_convrot.safetensors) → `models/text_encoders/`
- [minimax_h3_image_vae_fp16.safetensors](https://huggingface.co/Comfy-Org/MiniMax-H3-Image/blob/main/vae/minimax_h3_image_vae_fp16.safetensors) → `models/vae/`

### [FLUX.2 Klein Base 9B](../workflows/12_Local_FLUX2_Klein_Base_9B.json)

- [flux-2-klein-base-9b-fp8.safetensors](https://huggingface.co/black-forest-labs/FLUX.2-klein-base-9b-fp8/blob/main/flux-2-klein-base-9b-fp8.safetensors) → `models/diffusion_models/`
- [qwen_3_8b_fp8mixed.safetensors](https://huggingface.co/Comfy-Org/flux2-klein-9B/blob/main/split_files/text_encoders/qwen_3_8b_fp8mixed.safetensors) → `models/text_encoders/`
- [flux2-vae.safetensors](https://huggingface.co/Comfy-Org/flux2-dev/blob/main/split_files/vae/flux2-vae.safetensors) → `models/vae/`

## Si le rendu échoue

- **Fichier introuvable** — Vérifiez l’extension, le nom complet, le dossier et la sélection du chargeur. Le dossier de l’extension ne contient aucun poids de modèle.
- **Mémoire vidéo insuffisante** — Essayez une image à la fois et une taille plus petite dans le bloc 05, par exemple 640 × 800 en 4:5 ou 720 × 1280 en 9:16.
- **Nœud API absent** — Vérifiez la version de ComfyUI et la disponibilité des nœuds partenaires. Pour une erreur à l’exécution, contrôlez la connexion, le compte et les crédits. Testez la fiche 00 pour isoler un problème des six nœuds Atelier.

Les images apparaissent dans le dossier de sortie de ComfyUI, sous `Atelier_Personnages`. Les workflows de texte seuls affichent les aperçus sur le canevas.
