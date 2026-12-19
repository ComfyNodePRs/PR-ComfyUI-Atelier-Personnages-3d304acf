"""Atelier Personnages · ComfyUI | Local, sans dépendance externe."""
from random import Random
import re
from .vestiaire import LOOKS

WEB_DIRECTORY = "./js"
__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS", "WEB_DIRECTORY"]

HASARD = "Au hasard"
LIBRE = "— Libre —"
STYLES = {
    "Cinématographique photoréaliste": "Photorealistic cinematic still, shot on 35 mm film, lifelike skin with subtle pores, fine film grain, soft highlight rolloff, true to life materials",
    "Pixar 3D": "Stylized Pixar-like 3D animated feature, appealing round sculpted shapes, large expressive eyes, soft translucent skin, tactile cloth and luminous bounced light",
    "Disney 3D": "Disney-like 3D musical fairy tale animation, elegant flowing silhouettes, graceful expressive features, sweeping locks of hair, luminous jewel tones, soft magical rim light",
    "DreamWorks 3D": "DreamWorks-like theatrical 3D animation, bold angular shape language, exaggerated expressive brows, cheeky asymmetry, graphic silhouettes and dramatic light",
    "ILM Studio (VFX photoréaliste)": "Photoreal live-action VFX film still in the tradition of ILM, physically accurate reflections, detailed material wear, atmospheric depth, anamorphic lens, seamless practical and digital effects",
    "Weta Digital (fantasy photoréaliste)": "Epic high fantasy live-action VFX in the tradition of Weta Digital, lifelike anatomy, exquisitely weathered handcrafted costume, intricate organic textures, atmospheric mist, grounded naturalism",
    "Manga (N&B)": "Black and white Japanese manga illustration, strictly monochrome, pure black India ink on white paper, expressive tapered nib strokes, screentone dots and crisp black shadow shapes",
    "Anime couleur": "Color anime key visual, clean fine hand drawn outlines, expressive eyes, stylized hair clumps, flat vivid local colors and sharply defined two-tone cel shading",
    "Disney 2D classique": "Classic hand drawn Disney-like cel animation, clean flowing ink contours, graceful line of action, painted gouache background, warm flat colors and simple cel shadows",
    "Animation japonaise peinte (Ghibli-esque)": "Hand drawn Japanese animated film still with a gentle Ghibli-like atmosphere, understated expressive faces, delicate pencil contours, softly sunlit hand painted watercolor scenery",
    "BD franco-belge (ligne claire)": "Franco-Belgian ligne claire comic panel, precise even-width black contours, flat bright color fills, simplified faces and meticulously drawn scenery, full bleed",
    "Comic book américain": "American superhero comic book illustration, dynamic foreshortening, bold brush inking, hard-edged shadows, saturated color separations and Ben Day dots",
    "Pin-Up rétro (années 50)": "1950s vintage pin-up advertising illustration of a fully dressed adult, playful confident attitude, airbrushed gouache, rosy cheeks, coral and turquoise palette, aged cream paper",
    "Aquarelle": "Traditional translucent watercolor on rough cold pressed paper, diluted pigment blooms, lost and found edges, delicate graphite accents, luminous unpainted whites",
    "Peinture à l'huile classique": "Classical oil painting on linen canvas, old master chiaroscuro, warm umber underpainting, translucent glazes, visible bristle marks, rich impasto highlights",
    "Concept art (jeu vidéo / film)": "Professional film and video game character concept art, readable silhouette, functional costume design, precise material callouts expressed through painting, confident digital brushwork, single polished character",
    "Dark fantasy réaliste": "Realistic dark fantasy artwork, gothic atmosphere, muted mineral colors, aged textures, deep shadows, cold mist and a faint ember glow, intricately detailed",
    "Low poly 3D": "Low poly 3D character render, large visibly triangulated planar facets, flat shaded geometry, simplified angular silhouette, matte color blocks, crisp polygonal shadows",
    "Stop-motion / Claymation": "Macro still of a handmade stop-motion plasticine puppet, visible thumbprints and tool marks in colored clay, tiny stitched fabric costume, miniature practical set, shallow depth of field",
    "Pixel art": "Authentic low resolution 16-bit pixel art, chunky visible square pixels, hard stepped contours, restricted 24-color palette, pixel clusters and deliberate dithering, nearest neighbor enlargement",
    "Roman graphique noir": "Noir graphic novel illustration, solid pools of jet black ink, stark white slashes of light, angular dry brush strokes, moody high contrast monochrome composition",
    "Art Nouveau / affiche Mucha": "Art Nouveau lithographic poster in the style of Alphonse Mucha, ornate circular floral halo, sinuous flowing contours, botanical arabesques, muted sage, ochre and gold on cream paper, image only",
}
def table(fr, en):
    keys, values = fr.split("|"), en.split("|")
    assert len(keys)==len(values)
    return dict(zip(keys,values))

GENRE = table("Femme|Homme|Personne androgyne","woman|man|androgynous adult")
TYPE = table("Humain|Elfe|Elfe sylvestre|Elfe noir|Demi-elfe|Nain|Hobbit / semi-homme|Gnome|Fée|Vampire|Loup-garou|Orque|Demi-orque|Gobelin|Troll|Ogre|Géant|Démon|Ange|Sylphe|Dryade|Sirène / Triton|Centaure|Satyre|Draconide|Homme-lézard|Hybride félin|Hybride aviaire|Esprit|Golem|Androïde|Cyborg|Extraterrestre|Métamorphe","human|elf|wood elf|dark elf|half-elf|fantasy dwarf|halfling|gnome|fairy|vampire|werewolf|orc|half-orc|goblin|troll|ogre|giant|demon|angel|sylph|dryad|merfolk|centaur|satyr|dragonborn|lizardfolk|feline humanoid|avian humanoid|spectral|golem|humanoid android|cyborg|humanoid alien|shapeshifter")
ESPECE={"type":TYPE,"oreilles":table("Humaines|Pointues|Très longues|Félines|Lupines|Palmées","round human ears|pointed ears|long tapered ears|cat ears|wolf ears|webbed ears"),
"cornes":table("Sans cornes|Bélier|Droites|Ramifiées|Recourbées","hornless|curled ram horns|straight horns|branching antlers|swept-back horns"),
"ailes":table("Sans ailes|Plumes|Membranes|Insecte|Cristal","wingless|feather wings|leathery wings|iridescent insect wings|crystalline wings"),
"surface":table("Peau humaine|Écailles|Fourrure|Plumes|Écorce|Pierre|Métal|Cristal|Bioluminescence","human skin|overlapping scales|dense fur|fine feather coat|bark skin|stone skin|brushed metal surface|crystalline surface|bioluminescent skin"),
"dents":table("Humaines|Crocs|Défenses","ordinary teeth|visible fangs|lower tusks")}
NATURE={"Elfe":"oreilles","Elfe sylvestre":"oreilles","Elfe noir":"oreilles","Demi-elfe":"oreilles","Vampire":"dents","Loup-garou":"surface","Orque":"dents","Fée":"ailes","Ange":"ailes","Draconide":"surface","Homme-lézard":"surface"}
NATURE_EN={"oreilles":"tapered pointed ears","dents":"small visible fangs","surface":"overlapping scales","ailes":"translucent fairy wings"}
CORPS = table("Élancée|Athlétique|Menue|Robuste|Ronde|Musclée|Longiligne","slender build|athletic build|petite build|stocky build|full figure|muscular build|tall lanky frame")
PEAU = table("Claire|Porcelaine|Dorée|Olive|Brune|Brun foncé|Ébène","light skin|porcelain skin|golden tan skin|olive skin|brown skin|deep brown skin|very dark brown skin")
VISAGE = table("Ovale|Rond|Anguleux|Allongé|Carré|En cœur","oval face|round face|angular face|long face|square jaw|heart-shaped face")
YEUX = table("Verts|Bleus|Noisette|Gris|Marron|Ambre|Bleu glacier|Noirs","green eyes|blue eyes|hazel eyes|grey eyes|brown eyes|amber eyes|ice blue eyes|very dark eyes")
CHEVEUX = table("Cuivrés|Bruns|Noirs|Châtains|Blonds|Auburn|Argentés|Blancs|Bleu nuit|Roses","copper|dark brown|black|chestnut|blond|auburn|silver|white|midnight blue|rose pink")
COUPE = table("Carré ondulé|Très courts|Boucles courtes|Longs et lisses|Longues boucles|Queue de cheval|Tresse|Chignon|Afro|Crâne rasé","a wavy bob|a short cropped cut|short curls|long straight hair|long flowing curls|a high ponytail|a thick braid|a messy bun|a rounded afro|a shaved head")
PILOSITE = table("Sans barbe|Barbe de trois jours|Barbe courte|Barbe longue|Moustache|Bouc","clean-shaven face|light stubble|short beard|long beard|moustache|goatee")
ROLE = table("Aviateur|Explorateur|Scientifique|Détective|Musicien|Guerrier|Mage|Artisan|Pilote spatial|Mécanicien|Marin|Archer","aviator|explorer|scientist|detective|musician|warrior|mage|artisan|starship pilot|mechanic|sailor|archer")
EPOQUE = {
 "Préhistoire":"prehistoric era",
 "Antiquité égyptienne":"ancient Egypt",
 "Antiquité gréco-romaine":"Greco-Roman antiquity",
 "Haut Moyen Âge / Vikings":"early Middle Ages, Viking Age",
 "Moyen Âge (XIe–XVe)":"medieval period between the 11th and 15th centuries",
 "Renaissance (XVe–XVIe)":"Renaissance, 15th to 16th century",
 "XVIIe siècle (Baroque)":"17th century Baroque period",
 "XVIIIe siècle (Lumières)":"18th century Age of Enlightenment",
 "Ère napoléonienne / Restauration (1800–1840)":"Napoleonic era or Restoration, 1800 to 1840",
 "Ère victorienne (1840–1900)":"Victorian era, 1840 to 1900",
 "Belle Époque (1890–1914)":"Belle Époque, 1890 to 1914",
 "Années folles (1920–1935)":"Roaring Twenties and early 1930s, 1920 to 1935",
 "Années 1940–1950":"1940s to 1950s",
 "Sixties & Seventies (1960–1979)":"1960s to 1970s",
 "Années 80–90":"1980s to 1990s",
 "Contemporain (2000–aujourd'hui)":"contemporary world, 2000 to the present",
 "Futur proche (2035–2100)":"near future, 2035 to 2100",
 "Science-fiction lointaine":"far future science fiction",
 "Fantasy médiévale":"medieval fantasy world",
 "Steampunk":"steampunk world",
 "Cyberpunk":"cyberpunk world",
 "Post-apocalyptique":"post-apocalyptic world",
}
TENUE = table("Blouson de vol|Tenue de ville|Costume élégant|Robe de soirée|Armure|Tunique et cape|Combinaison spatiale|Trench-coat|Tenue de travail|Veste de randonnée","shearling collar leather flight jacket over a cream shirt, tailored trousers and boots|casual denim jacket, cotton shirt, trousers and sneakers|tailored three-piece suit and leather shoes|flowing satin evening gown and heels|engraved plate armor and greaves|woven tunic, traveling cloak and boots|detailed pressure suit and magnetic boots|belted trench coat, dark trousers and brogues|worn canvas overalls and sturdy boots|technical hiking jacket, cargo pants and hiking boots")
EXPRESSION = table("Concentrée|Neutre|Sourire discret|Joie|Colère|Tristesse|Peur|Surprise|Défi|Mélancolie","focused gaze|neutral expression|a subtle smile|joyful laughter|angry frown|sorrowful eyes|fearful expression|surprised eyes|defiant gaze|melancholy gaze")
POSE = table("Au repos|En marche|Bras croisés|Assise|En mouvement|Main sur la hanche|Debout de manière symétrique","relaxed posture|walking forward|arms crossed|seated|dynamic action pose|one hand on hip|standing symmetrically, arms at sides")
PLAN = table("Portrait|Gros plan|Plan taille|Plan américain|En pied|Plan large","head and shoulders portrait, entire head in frame|tight close-up of the face|waist-up medium shot|framed from mid-thigh upwards|full body from head to toe, both feet visible with space below them|wide establishing shot, figure visible in the environment")
FICHE="Planche personnage / Character sheet"
EMOTIONS="Planche d’expressions / Emotion sheet"
PLAN[FICHE]="Orthographic character turnaround sheet of ONE design repeated exactly four times in a single horizontal row. Four equally spaced full-length views from left to right: front, three-quarter front, side profile, back. Neutral standing pose with arms slightly out, aligned heads and feet, every figure fully visible, identical costume and proportions"
PLAN[EMOTIONS]="Facial expression sheet, exact grid of three columns and two rows. Six evenly spaced head-and-shoulders portraits of the SAME character. Top row: neutral, joyful, angry. Bottom row: sad, surprised, frightened. Identical camera angle, face, age, hairstyle, costume and scale in every panel"
ANGLE = table("Trois quarts|Face|Profil gauche|Profil droit|Dos|Plongée|Contre-plongée","three-quarter view|straight-on front view|left-facing profile|right-facing profile|rear view from behind|high angle view|low angle view")
DECOR = table("Hangar d’aviation|Studio neutre|Rue urbaine|Forêt|Château|Atelier|Désert|Montagnes|Station spatiale|Café|Port","an aircraft hangar with a distant vintage aircraft|plain neutral studio backdrop|a city street|an ancient forest|a castle courtyard|a craftsman's workshop|desert dunes|alpine peaks|a space station|a small cafe|a harbor")
LIGHT = table("Lumière latérale douce|Heure dorée|Ciel couvert|Néons|Bougies|Clair de lune|Contre-jour|Studio diffus","soft directional side light|warm golden hour|diffuse overcast daylight|neon city lights|candlelight|silvery moonlight|dramatic backlight|diffuse studio lighting")
# Les libellés sont enregistrés tels quels dans les workflows.
DEFAULT_FORMAT = "Vertical 4:5 · 896 × 1120"
FORMATS = {
    DEFAULT_FORMAT: (896,1120),
    "Vertical 2:3 · 832 × 1248": (832,1248),
    "Carré · 1024 × 1024": (1024,1024),
    "Paysage 3:2 · 1248 × 832": (1248,832),
    "Cinéma 16:9 · 1536 × 864": (1536,864),
    "Grand 4:5 · 1536 × 1920": (1536,1920),
    "Essai 4:5 · 640 × 800": (640,800),
}
for orientation, sizes in (
    ("Vertical", [
        ("9:16",720,1280), ("9:16",864,1536), ("9:16",1152,2048), ("9:16",2160,3840),
        ("3:4",864,1152), ("3:4",1152,1536), ("4:5",1024,1280), ("2:3",1024,1536),
        ("5:7",800,1120), ("9:10",1008,1120), ("10:16",800,1280), ("1:2",768,1536),
        ("9:21",672,1568), ("1:3",576,1728), ("1:4",512,2048), ("1:8",384,3072),
    ]),
    ("Carré", [("1:1",768,768), ("1:1",1536,1536), ("1:1",2048,2048)]),
    ("Paysage", [
        ("16:9",1280,720), ("16:9",2048,1152), ("16:9",3840,2160),
        ("4:3",1152,864), ("4:3",1536,1152), ("5:4",1120,896), ("5:4",1280,1024),
        ("3:2",1536,1024), ("7:5",1120,800), ("10:9",1120,1008), ("16:10",1280,800),
        ("2:1",1536,768), ("21:9",1568,672), ("3:1",1728,576), ("4:1",2048,512), ("8:1",3072,384),
    ]),
):
    for ratio, width, height in sizes:
        FORMATS[f"{orientation} {ratio} · {width} × {height}"] = (width,height)

TRAITS={"genre":GENRE,"teint":PEAU,"visage":VISAGE,"yeux":YEUX,
"forme des yeux":table("En amande|Ronds|Enfoncés|Paupières tombantes|Étirés","almond-shaped eyes|round eyes|deep-set eyes|hooded eyes|elongated eyes"),
"sourcils":table("Fins|Épais|Droits|Arqués|Broussailleux","fine eyebrows|thick brows|straight brows|arched brows|bushy eyebrows"),
"nez":table("Droit|Aquilin|Court|Retroussé|Large|Fin|Arrondi","straight nose|aquiline nose|short nose|upturned nose|broad nose|narrow nose|rounded nose"),
"lèvres":table("Fines|Pleines|Définies|Asymétriques","thin lips|full lips|defined cupid's bow|asymmetrical lips"),
"peau":table("Lisse|Taches de rousseur|Ridules|Rides marquées|Marques de soleil|Grain prononcé","smooth skin|freckles|fine expression lines|deep wrinkles|sun-weathered skin|visible skin texture"),
"cheveux":CHEVEUX,"coupe":COUPE,"pilosité":PILOSITE}
CORPS.update(table("Trapue|En V|En A|En H|En X|En O|Fine|Massive|Sport d’endurance","short stocky build|inverted triangle silhouette|pear-shaped silhouette|rectangular silhouette|hourglass silhouette|oval silhouette|slim build|large heavy build|lean endurance athlete build"))
MORPHO={"silhouette":CORPS,
"stature":table("Très petite|Petite|Moyenne|Grande|Très grande","very short stature|short stature|average height|tall|very tall"),
"corpulence":table("Frêle|Mince|Moyenne|Forte|Très forte","slight frame|lean build|medium build|heavyset build|very full build"),
"musculature":table("Peu marquée|Tonique|Sèche|Développée|Très développée","soft musculature|toned muscles|wiry muscles|defined muscles|powerfully muscular"),
"épaules":table("Étroites|Moyennes|Larges|Tombantes|Carrées","narrow shoulders|average shoulders|wide shoulders|sloping shoulders|square shoulders"),
"buste":table("Court|Long|Fin|Large|Puissant","short torso|long torso|slender torso|broad chest|powerful torso"),
"taille":table("Marquée|Droite|Large|Haute|Basse","defined waist|straight waist|broad waist|high waist|low waist"),
"bassin":table("Étroit|Moyen|Large","narrow hips|medium hips|wide hips"),
"jambes":table("Courtes|Proportionnées|Longues|Fines|Puissantes","short legs|proportionate legs|long legs|slender legs|powerful legs"),
"posture":table("Droite|Voûtée|Souple|Raide|Asymétrique","upright posture|stooped posture|supple posture|stiff posture|weight shifted to one side")}
AUTO="Selon l’époque"
TENUE={AUTO:"clothing appropriate to the chosen period, place and profession",**TENUE}
CLASSE=table("Populaire|Modeste|Artisanat et commerce|Classe moyenne|Bourgeoisie|Fortunée|Aristocratie|Cour et pouvoir","working-class background|modest means|artisan or merchant background|middle-class background|prosperous bourgeois family|wealthy background|aristocracy|ruling elite")
SITUATION=table("Quotidien|Travail|Voyage|Cérémonie|Soirée|Combat|Deuil|Fête","everyday attire|functional work attire|traveling clothes|ceremonial attire|evening wear|battle-ready attire|mourning attire|festive dress")
HABITS={"époque du film":EPOQUE,"classe sociale":CLASSE,"rôle":ROLE,"occasion":SITUATION,"tenue":TENUE,
"dessus":table("Chemise|Chemisier|Tunique|Pourpoint|Corsage|Gilet|Pull|T-shirt|Veste|Cuirasse|Parka|Manteau|Cape|Blazer|Blouson","shirt|blouse|tunic|doublet|bodice|waistcoat|sweater|T-shirt|jacket|breastplate|parka|coat|cloak|blazer|bomber jacket"),
"bas":table("Pantalon|Jean|Jupe longue|Jupe droite|Jupe plissée|Braies|Chausses|Culotte au genou|Sarouel|Pantalon cargo","trousers|jeans|long skirt|straight skirt|pleated skirt|loose breeches|hose|knee breeches|harem trousers|cargo trousers"),
"chaussures":table("Sandales|Souliers|Bottines|Bottes|Baskets|Escarpins|Sabots|Mocassins","sandals|leather shoes|ankle boots|tall boots|sneakers|pumps|wooden clogs|loafers"),
"coiffe":table("Chapeau|Bonnet|Voile|Casquette|Turban|Couronne|Casque|Haut-de-forme|Béret|Foulard","brimmed hat|bonnet|veil|cap|turban|crown|helmet|top hat|beret|headscarf"),
"état":table("Neuf|Impeccable|Porté|Rapiécé|Poussiéreux|Mouillé","brand new clothing|immaculate finish|worn edges|visible mending|dusty fabric|rain-soaked fabric")}

SCENE = {"style":STYLES,"cadrage":PLAN,"angle":ANGLE,"expression":EXPRESSION,"pose":POSE,"décor":DECOR,"lumière":LIGHT}
TABLES = {**ESPECE,**TRAITS,**MORPHO,**HABITS,**SCENE}
def menus(tables):
    return {k:([LIBRE,*v,HASARD],{"default":LIBRE if k not in ("type","genre","teint","visage","yeux","cheveux","coupe","silhouette","tenue","style","cadrage","angle","expression","pose","lumière") else next(iter(v)),
        "tooltip":"Libre omet ce critère. Au hasard utilise le numéro de tirage."}) for k,v in tables.items()}
def texte(conseil):
    return ("STRING",{"default":"","multiline":True,"dynamicPrompts":False,"tooltip":conseil+" Le texte est transmis tel quel, de préférence en anglais."})
class Bloc:
    CATEGORY="Atelier / Personnages"
    FUNCTION="lire"
    def lire(self,**kwargs):
        return (kwargs,)

class Espece(Bloc):
    RETURN_TYPES=("AP_ESPECE",)
    RETURN_NAMES=("espèce",)
    @classmethod
    def INPUT_TYPES(cls):
        return {"required":{**menus(ESPECE),"particularités":texte("Espèce originale, couleur, queue, transformation, facultés visibles.")}}

class Identite(Bloc):
    RETURN_TYPES=("AP_IDENTITE",)
    RETURN_NAMES=("identité",)
    @classmethod
    def INPUT_TYPES(cls):
        return {"required":{"âge":("INT",{"default":32,"min":0,"max":110,"tooltip":"0 = tirage adulte entre 18 et 80 ans. De 1 à 17, le style pin-up est exclu."}),
            "origine ethnique":("STRING",{"default":"","tooltip":"Facultatif. Origine indiquée par le créateur, sans déduction physique."}),"nationalité":("STRING",{"default":"","tooltip":"Facultative, indépendante de l’origine."}),
            **menus(TRAITS),"signes particuliers":texte("Traits, cicatrice, taches de rousseur, coiffure personnalisée.")}}

class Morphologie(Bloc):
    RETURN_TYPES=("AP_MORPHO",)
    RETURN_NAMES=("morphologie",)
    @classmethod
    def INPUT_TYPES(cls):
        return {"required":{**menus(MORPHO),"détails corporels":texte("Taille en cm, mains, tatouages, démarche ou autre précision.")}}

class Costume(Bloc):
    RETURN_TYPES=("AP_COSTUME",)
    RETURN_NAMES=("costume",)
    @classmethod
    def INPUT_TYPES(cls):
        return {"required":{**menus(HABITS),"année et lieu":("STRING",{"default":"","dynamicPrompts":False,"tooltip":"Préciser le lieu et la date, par exemple Paris, 1905."}),"accessoires et matières":texte("Vêtements, accessoires et matières.")}}

class MiseEnScene(Bloc):
    RETURN_TYPES=("AP_SCENE",)
    RETURN_NAMES=("scène",)
    @classmethod
    def INPUT_TYPES(cls):
        fmt = (list(FORMATS), {"default":DEFAULT_FORMAT, "tooltip":"Largeur × hauteur en local. Pour un moteur payant, cliquez ensuite sur « Appliquer le format à l’API ». Les grandes tailles demandent plus de mémoire. Sur les planches, le 4:5 par défaut passe en paysage en local."})
        return {"required":{**menus(SCENE),"format local":fmt,"personnage":("STRING",{"default":"","tooltip":"Nom de la fiche, non envoyé au modèle dans le prompt."}),"jeu et intention":("STRING",{"default":"","tooltip":"Donner une action visible, par exemple hiding a letter behind her back."}),"direction artistique":texte("Style personnel, palette, action, décor ou cadrage.")}}

def joindre(*items):
    return ", ".join(t.strip(" ,.") for t in items if t.strip(" ,."))

class Composer(Bloc):
    RETURN_TYPES=("STRING","INT","INT","STRING")
    RETURN_NAMES=("prompt","largeur","hauteur","fiche FR")
    FUNCTION="composer"
    @classmethod
    def INPUT_TYPES(cls):
        return {"required":{"espèce":("AP_ESPECE",),"identité":("AP_IDENTITE",),"morphologie":("AP_MORPHO",),"costume":("AP_COSTUME",),"scène":("AP_SCENE",),
                "tirage":("INT",{"default":42,"min":0,"max":2147483647,"control_after_generate":True,
                    "tooltip":"Changer ce nombre ne modifie que les menus Au hasard et un âge à zéro. Pour un tirage à chaque image, choisir randomize."})}}
    def composer(self,espèce,identité,morphologie,costume,scène,tirage):
        data={**espèce,**identité,**morphologie,**costume,**scène}
        age=data["âge"] or Random(f"ap1/{tirage}/age").randint(18,80)
        fr, en={},{}
        for key,table in TABLES.items():
            val=data[key]
            choices=list(table)
            if key=="style" and age<18:
                choices=[s for s in choices if not s.startswith("Pin-Up")]
                if val.startswith("Pin-Up"):
                    raise ValueError("Le style Pin-Up rétro est réservé aux adultes. Choisir un autre style ou un âge adulte.")
            if val==HASARD:
                val=Random(f"ap1/{tirage}/{key}").choice(choices)
            fr[key]=val
            en[key]="" if val==LIBRE else table[val]
        if fr["coupe"]=="Crâne rasé":
            en["cheveux"]=""
            fr["cheveux"]="sans objet"
        hair=(en["cheveux"]+" hair") if en["cheveux"] else ""
        subject=en["genre"] or ("person" if age>=18 else "child")
        if age<18:
            subject={"woman":"girl","man":"boy","androgynous adult":"young person"}.get(subject,subject)
        who=" ".join(filter(None,[f"One {age}-year-old",en["type"],subject]))
        period=joindre(en["époque du film"],data["année et lieu"])
        period_line=("Setting: "+period+". Match the clothing, grooming, props and architecture to that time and place") if period else ""
        outfit=en["tenue"]
        if fr["tenue"]==AUTO and fr["époque du film"]!=LIBRE:
            level=1 if fr["classe sociale"]==LIBRE else (0,0,1,1,2,2,2,2)[list(CLASSE).index(fr["classe sociale"])]
            pair=LOOKS[list(EPOQUE).index(fr["époque du film"])][2*level:2*level+2]
            if fr["genre"] in ("Homme","Femme"):
                outfit=pair[int(fr["genre"]=="Homme")]
            else:
                outfit="gender-neutral garments appropriate to the period and social background"
        if any(en[k] for k in ("dessus","bas")) and fr["tenue"]==AUTO:
            outfit="period-appropriate ensemble" if period else ""
        origin=data["origine ethnique"].strip()
        nation=data["nationalité"].strip()
        creature=fr["type"]
        default_feature=NATURE.get(creature)
        if default_feature and not en[default_feature]:
            en[default_feature]={"Loup-garou":"lupine muzzle and fur","Ange":"feathered wings","Orque":"lower tusks"}.get(creature,NATURE_EN[default_feature])
        if creature in ("Hobbit / semi-homme","Gnome","Nain","Géant") and not en["stature"]:
            en["stature"]="towering giant stature" if creature=="Géant" else "short fantasy stature"
        sheet=fr["cadrage"] in (FICHE,EMOTIONS)
        w,h=FORMATS[data["format local"]]
        if sheet:
            for key in ("angle","pose","expression","décor"):
                en[key]=""
                fr[key]=LIBRE
            data["jeu et intention"]=""
            en["décor"]="plain light studio background, even spacing, consistent lighting"
            if data["format local"] == DEFAULT_FORMAT:
                w,h=(1536,864) if fr["cadrage"]==FICHE else (1248,832)
            elif w <= h:
                if fr["cadrage"] == FICHE:
                    en["cadrage"]="Character turnaround sheet, two columns and two rows. Four full-length views of ONE character in reading order: front, three-quarter front, side profile, back. Neutral standing pose, identical costume, proportions and scale, feet fully visible"
                else:
                    en["cadrage"]="Facial expression sheet, two columns and three rows. Six portraits of the SAME character in reading order: neutral, joyful, angry, sad, surprised, frightened. Identical camera angle, face, age, hairstyle, costume and scale"
        prompt=[
            joindre(en["cadrage"],en["style"]) if sheet else joindre(en["style"],en["cadrage"],en["angle"]),
            joindre(who,en["rôle"],origin+" heritage" if origin else "","nationality "+nation if nation else "",en["classe sociale"]),
            joindre(*(en[k] for k in list(ESPECE)[1:]),data["particularités"]),
            joindre(*(en[k] for k in MORPHO),data["détails corporels"]),
            joindre(*(en[k] for k in list(TRAITS)[1:9]),hair,en["coupe"],en["pilosité"],data["signes particuliers"]),
            period_line,
            joindre("Wearing "+outfit if outfit else "",en["occasion"],*(en[k] for k in list(HABITS)[5:]),data["accessoires et matières"]),
            joindre(en["expression"],en["pose"],data["jeu et intention"],en["décor"],en["lumière"]),
            data["direction artistique"].strip(),
            "One consistent original design across all panels. No text, labels or watermark" if sheet else "Single original character, full bleed composition without lettering or watermark"
        ]
        prompt=". ".join(s.rstrip(" .") for s in prompt if s)+"."
        if fr["style"] in ("Manga (N&B)","Roman graphique noir"):
            prompt=re.sub(r"\b(?:burgundy|red|blue|green|teal|amber|copper|chestnut|auburn|pink|blond|hazel|golden|purple|turquoise|orange|yellow|crimson|violet)\b","",prompt,flags=re.I)
            prompt=" ".join(prompt.split())+" Entire image in pure black and white ink only. All fabric, eyes and hair rendered in grayscale."
        lines=[data["personnage"],f"Tirage {tirage}   ·   {age} ans",fr["style"],f"Format local · {w} × {h}","Origine · "+origin if origin else "","Nationalité · "+nation if nation else ""]
        for group,free in [(ESPECE,"particularités"),(TRAITS,"signes particuliers"),(MORPHO,"détails corporels"),(HABITS,"accessoires et matières"),(SCENE,"direction artistique")]:
            lines.append(" · ".join(k.capitalize()+" = "+fr[k] for k in group if k!="style" and fr[k]!=LIBRE))
            if group is HABITS and data["année et lieu"].strip(): lines.append(data["année et lieu"].strip())
            if data[free].strip(): lines.append(data[free].strip())
        lines.extend([data["jeu et intention"],"Costume proposé (EN) · "+outfit if outfit else ""])
        return (prompt,w,h,"\n".join(t for t in lines if t))

NODE_CLASS_MAPPINGS={"APEspeceV1":Espece,"APIdentiteV1":Identite,"APMorphologieV1":Morphologie,"APCostumeV1":Costume,"APSceneV1":MiseEnScene,"APComposerV1":Composer}
NODE_DISPLAY_NAME_MAPPINGS=dict(zip(NODE_CLASS_MAPPINGS,["Espèce et attributs","Identité et visage","Morphologie","Époque et vestiaire","Style et mise en scène","Tirage et composition"]))
