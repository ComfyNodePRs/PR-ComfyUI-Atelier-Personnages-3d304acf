[← Accueil](../README.md) · [Générateurs et installation des modèles](MODELES.md)

# Guide des six nœuds

Les blocs **01 à 05** décrivent le personnage. Le bloc **06** rassemble les choix dans un prompt en anglais et une fiche en français. Il fournit aussi la largeur et la hauteur locales. Les menus sont traduits en anglais automatiquement. Les champs de texte restent dans la langue saisie.

Pour commencer, ouvrez [00 · Fiche seule](../workflows/00_Fiche_seule_sans_generation.json). Les numéros des blocs indiquent leur rôle dans le graphe. Les numéros des fichiers indiquent quel workflow ouvrir.

## Premier portrait

Ouvrir la fiche **00** pour travailler sans génération. L’exemple représente Alix, 32 ans, à Paris en 1905. Modifier les cinq blocs de gauche, puis exécuter.

1. **Espèce** — Humain, elfe, nain, hobbit, vampire, loup-garou ou autre. Les oreilles, ailes, cornes, dents et surfaces peuvent être précisées. Certaines espèces suggèrent des attributs par défaut.
2. **Identité** — Choisir le genre et l’âge. L’origine ethnique et la nationalité sont facultatives et indépendantes du teint. Le nom du personnage sert à repérer la fiche.
3. **Morphologie** — Partir d’une silhouette puis compléter les proportions utiles. Pour voir les jambes et les chaussures, sélectionner **En pied** dans le bloc 05.
4. **Époque et vestiaire** — Avec **Selon l’époque**, choisir une période, un genre et une classe sociale. Laisser **dessus** et **bas** libres. Le catalogue de fiction associe 22 périodes à deux coupes et trois niveaux de ressources, soit 132 propositions. Huit milieux sociaux apportent des nuances au prompt. Sans classe précise, le niveau intermédiaire est utilisé. Les tenues ne constituent pas une reconstitution historique documentée.
5. **Style et mise en scène** — Choisir le rendu, le cadrage et la lumière. Le champ *jeu et intention* accepte une action observable. Exemple en anglais, `holding a folded letter behind her back`. Le texte libre reste dans la langue saisie. Privilégier l’anglais pour le mélanger aux menus traduits.

**Changer d’époque.** Effacer ou remplacer aussi « Paris, 1905 » et les accessoires de l’exemple. Pour une tenue sur mesure, sélectionner « Libre » dans *tenue*, puis choisir les pièces. Un dessus ou un bas manuel remplace l’ensemble automatique. Vérifier les incompatibilités entre époque, métier, accessoires et coupe.

## Exercice en pied

<img src="../galerie/Orme.png" width="310" alt="Orme en pied dans la forêt, cape verte et arc à la main">

1. Ouvrez [14 · Orme](../workflows/14_Orme_En_pied.json). Ce workflow ne génère que du texte. Le rendu ci-dessus provient du [workflow 07 avec Z-Image Turbo](../workflows/07_Exemple_Elfe.json).
2. Dans le bloc 05, gardez **En pied**, passez de **Forêt** à **Montagnes** et choisissez **Heure dorée**. Adaptez le champ *jeu et intention* en remplaçant la recherche de traces dans la forêt par `following tracks in the snow`.
3. Pour explorer seulement la lumière, ouvrez les cadenas, sélectionnez **Tout verrouiller**, puis ouvrez le cadenas de **Lumière** et validez. Répétez le tirage et comparez les prompts en exécutant la fiche après chaque changement.

## Formats et proportions

Dans **05 → format local**, choisir parmi 42 tailles. Pour un personnage entier sur téléphone, essayer **En pied** et **Vertical 9:16 · 1152 × 2048**. Les autres tailles 9:16 sont 720 × 1280, 864 × 1536 et 2160 × 3840. Pour un premier essai en local, privilégier 720 × 1280 ou 864 × 1536. Les grandes tailles consomment davantage de mémoire vidéo.

Les sorties largeur et hauteur du bloc 06 pilotent les workflows locaux. Pour une API, cliquer sur **Appliquer le format à l’API** dans le bloc 05 après avoir choisi le format. Ce bouton ne lance aucune génération. Vérifier le réglage et le coût sur le nœud du fournisseur avant chaque exécution. Le bouton effectue une copie ponctuelle. Les deux menus restent indépendants.

| Moteur | Effet du bouton |
|---|---|
| Nano Banana 3 | Copie le rapport dans `aspect_ratio` et conserve la résolution 1K, 2K, 4K ou 8K. Par exemple, 9:16 en 2K. Le moteur détermine les pixels. |
| GPT-Image 2.6 Sunburst | Copie les pixels dans `size` ou dans les dimensions personnalisées compatibles. Pour du 9:16, 1152 × 2048 et 2160 × 3840 sont des tailles prédéfinies. |
| Seedream 5.0 Pro | Cherche le même rapport dans la gamme de résolution déjà sélectionnée. |

Le bouton attend un seul moteur compatible relié à la sortie prompt du bloc 06. Un message signale les formats indisponibles. Dans ce cas, choisir un autre format ou le régler directement sur le moteur. Le format indiqué dans la fiche est toujours celui des sorties locales.

## Portrait, silhouette et planches

| Exemple | Résultat demandé |
|---|---|
| [07 · Orme](../workflows/07_Exemple_Elfe.json) | Archer elfe en pied, cheveux argentés, cape verte, forêt. |
| [08 · Casting](../workflows/08_Exemple_Casting.json) | Exemple de tirage partiel avec un fond fixe. |
| [10 · Character sheet](../workflows/10_Planche_personnage.json) | Une planche de quatre vues en pied, face, trois quarts, profil et dos. |
| [11 · Emotion sheet](../workflows/11_Planche_expressions.json) | Deux rangées de trois portraits, neutralité, joie, colère, tristesse, surprise et peur. |

Ces quatre exemples utilisent Z-Image Turbo. Les modes sont accessibles dans **cadrage** avec chaque moteur. En mode planche, le système remplace les consignes d’angle, de pose, d’expression, d’action et de décor. Le format initial 896 × 1120 conserve le paysage automatique en local pour les anciens exemples. Pour une planche verticale, choisir un autre format vertical, par exemple 1024 × 1280 ou 1152 × 2048. La disposition passe à deux colonnes. Pour une planche horizontale, privilégier 16:9 pour les vues et 3:2 pour les expressions.

Pour préparer une planche sans charger de modèle, ouvrez [15 · Quatre vues](../workflows/15_Alix_Quatre_vues.json) ou [16 · Six expressions](../workflows/16_Alix_Six_expressions.json). Si vous repassez au portrait, effacez aussi le texte de **direction artistique** qui décrit les vues ou les expressions.

Une planche est générée en une seule image. Le nombre de vues, les poses, les détails de costume et la ressemblance peuvent varier. Vérifier le résultat avant de l’utiliser comme référence de production.

## Les boutons du bloc 06 · Tirage et composition

Ces actions modifient les cinq blocs reliés au compositeur. Elles fonctionnent aussi dans les anciens workflows Atelier. Les boutons ne lancent aucune génération. Pour essayer sans frais, ouvrir **00** et laisser l’exécution automatique de ComfyUI désactivée.

| Bouton | Effet |
|---|---|
| **🔒 Gérer les cadenas** | Protège au choix les 45 menus, l’âge et les 10 textes. Un clic sur une ligne ferme ou ouvre son cadenas. Les commandes par bloc permettent de garder, par exemple, tout le visage. |
| **Remettre à zéro sauf cadenas** | Place les menus non verrouillés sur « Libre », vide les textes non protégés et réinitialise l’âge et le tirage quand ils sont libres. |
| **Tirer au hasard sauf cadenas** | Change les menus et l’âge non protégés, efface les textes non protégés et choisit un nouveau numéro de tirage si possible. L’âge aléatoire est compris entre 18 et 80 ans. |
| **Annuler la dernière action** | Restaure les valeurs modifiées par le dernier tirage ou la dernière remise à zéro. Les paramètres actuellement verrouillés sont conservés. Cet historique disparaît au rechargement. |

### Exemple de casting

Pour tester directement les deux cadenas « Humain » et « Femme », ouvrir [13 · Casting avec cadenas](../workflows/13_Cadenas_Humain_Femme.json) et cliquer sur **Tirer au hasard sauf cadenas**. Cet exemple produit uniquement du texte. Pour reproduire ce réglage dans les autres workflows, suivre les étapes ci-dessous.

1. Dans **01**, choisir **Humain** pour le type. Dans **02**, choisir **Femme** pour le genre.
2. Dans **06**, ouvrir **Gérer les cadenas** puis **Garder type et genre**. Ce raccourci ajoute ces deux paramètres aux cadenas existants. Verrouiller aussi le nom pour le conserver.
3. Cliquer sur **Valider et tirer au hasard**. Répéter avec **Tirer au hasard sauf cadenas**. Pour un humain, les attributs d’espèce restent humains, sauf choix verrouillé. Pour une femme, le tirage choisit « Sans barbe » sauf si la pilosité est verrouillée.
4. Enregistrer le workflow au format JSON standard pour conserver les cadenas. Pour repartir de zéro, choisir **Tout déverrouiller**, **Valider**, puis **Remettre à zéro sauf cadenas**.

Les cadenas protègent des actions du bloc 06. On peut toujours modifier une valeur à la main. « Libre » verrouillé omet le critère. Un menu « Au hasard » verrouillé ou un âge verrouillé à 0 conserve le numéro de tirage afin de reproduire le choix. Le changer manuellement ou par une automatisation peut modifier le résultat. Pour une valeur garantie, choisir une valeur précise. Les entrées pilotées par un câble restent sous le contrôle de leur source.

Le format local, le moteur, sa graine, la qualité et le nombre d’images restent inchangés. Le tirage intégral peut mélanger des vêtements et des époques inattendus. Pour une tenue historique, choisir « Selon l’époque » et remettre dessus et bas sur « Libre ». Les aperçus de texte montrent le résultat de la dernière exécution.

Si les listes fonctionnent mais que les boutons manquent, vérifier que le dossier `js` a bien été installé, redémarrer le serveur ComfyUI puis actualiser l’interface. Pour mettre à jour l’extension, conserver les workflows personnels et mettre à jour les fichiers de l’extension, y compris le dossier `js`.

## Tirage et réutilisation

- **Libre** omet le critère du prompt. **Au hasard** utilise le numéro du nœud *Tirage et composition*. Les valeurs sélectionnées explicitement restent fixes. Un âge de 0 tire un adulte de 18 à 80 ans. Le style pin-up est réservé aux adultes.
- Pour varier seulement le style, sélectionner *Au hasard* sur *style* et changer le numéro de tirage. Pour un nouveau tirage à chaque exécution, passer son contrôle de `fixed` à `randomize`. Les variations de la graine du moteur changent le rendu séparément.
- Pour comparer deux moteurs, conserver les mêmes valeurs et le même numéro. Copier les cinq blocs de critères et le compositeur ensemble, puis connecter la sortie **prompt** au nouveau moteur et **largeur / hauteur** aux dimensions locales. Le guide HTML permet aussi de transférer les critères d’un JSON enregistré. Une graine identique ne garantit pas le même visage.
- Enregistrer une copie du workflow avec un nom distinct. Les nœuds de sauvegarde placent les images dans `Atelier_Personnages` sous le dossier de sortie configuré dans ComfyUI.

## Tests

Pour tester le transfert entre fiches et moteurs, lancer `node tests/test_guide.mjs` depuis la racine de l’extension.

Pour tester les commandes de l’interface avec Node.js et Python, lancer `node tests/test_actions.mjs` depuis la racine de l’extension. Le test simule les widgets de chaque workflow Atelier et contrôle les remises à zéro, les tirages et les restaurations.

Depuis la racine de l’extension, exécuter `python -m unittest discover -s tests -v`. Les tests couvrent les tirages, les planches, les graphes et les 132 propositions vestimentaires sans GPU ni connexion. Les modèles et leurs licences restent ceux de leurs éditeurs.
