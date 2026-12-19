"""Exécuter avec python -m unittest discover -s tests, sans ComfyUI."""
import importlib.util
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("atelier_tests", ROOT / "__init__.py")
ap = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = ap
spec.loader.exec_module(ap)


def composer(seed=42, **modifs):
    sections = []
    for cls in list(ap.NODE_CLASS_MAPPINGS.values())[:5]:
        data = {}
        for key, field in cls.INPUT_TYPES()["required"].items():
            default = field[1].get("default", "") if len(field) > 1 else field[0][0]
            data[key] = modifs.get(key, default)
        sections.append(cls().lire(**data)[0])
    return ap.Composer().composer(*sections, seed)


class TestAtelier(unittest.TestCase):
    def test_formats(self):
        self.assertEqual(len(ap.FORMATS), 42)
        self.assertEqual(len(set(ap.FORMATS.values())), len(ap.FORMATS))
        for label,(w,h) in ap.FORMATS.items():
            self.assertTrue(label.endswith(f"· {w} × {h}"))
            self.assertEqual((w%16,h%16), (0,0))
            a,b=map(int,label.split(" · ")[0].split()[-1].split(":")) if ":" in label else (1,1)
            self.assertEqual(w*b,h*a)
            for cadre in ["En pied","Portrait",ap.FICHE,ap.EMOTIONS]:
                if label == ap.DEFAULT_FORMAT and cadre in [ap.FICHE,ap.EMOTIONS]:
                    continue
                prompt,x,y,fiche=composer(cadrage=cadre, **{"format local":label})
                self.assertEqual((x,y),(w,h))
                self.assertIn(f"{w} × {h}",fiche)
                if w<h and cadre in [ap.FICHE,ap.EMOTIONS]:
                    self.assertIn("two columns",prompt)

    def test_vestiaire(self):
        silhouettes = set()
        for era in ap.EPOQUE:
            for genre in ["Femme", "Homme"]:
                for classe in ["Populaire", "Classe moyenne", "Fortunée"]:
                    infos = {"époque du film": era, "genre": genre, "classe sociale": classe}
                    prompt, _, _, fiche = composer(**infos)
                    outfit = fiche.split("Costume proposé (EN) · ")[-1]
                    self.assertIn(outfit, prompt)
                    silhouettes.add(outfit)
        self.assertEqual(len(silhouettes), 132)

    def test_tirage(self):
        args = {k: ap.HASARD for k in ap.TABLES}
        args.update(âge=0, yeux="Verts", coupe="Crâne rasé")
        a = composer(**args)
        self.assertEqual(a, composer(**args))
        self.assertNotEqual(a[0], composer(14, **args)[0])
        self.assertIn("Yeux = Verts", a[3])
        self.assertIn("Cheveux = sans objet", a[3])
        self.assertNotIn("Au hasard", a[3])
        self.assertEqual(composer(9)[0], composer(10)[0])

    def test_styles(self):
        self.assertEqual(len(ap.STYLES), 22)
        for style in ap.STYLES:
            self.assertIn(style, composer(style=style)[3])
        for t in ap.TYPE:
            self.assertIn("Type = "+t, composer(type=t)[3])

    def test_age(self):
        for i in range(200):
            self.assertNotIn("Pin-Up rétro", composer(i, âge=14, style=ap.HASARD)[3])
        with self.assertRaises(ValueError):
            composer(âge=12, style="Pin-Up rétro (années 50)")

    def test_planches(self):
        for cadre in [ap.FICHE, ap.EMOTIONS]:
            prompt, w, h, fiche = composer(cadrage=cadre)
            self.assertGreater(w, h)
            self.assertNotIn("relaxed posture", prompt)
            self.assertIn(cadre, fiche)

    def test_exemples(self):
        for key, expected in [("10", ap.FICHE), ("11", ap.EMOTIONS)]:
            file = next((ROOT / "workflows").glob(key+"*.json"))
            graph = json.loads(file.read_text("utf-8"))
            scene = next(n for n in graph["nodes"] if n["type"] == "APSceneV1")
            self.assertEqual(scene["widgets_values"][1], expected)

    def test_graphes(self):
        files = list((ROOT/"workflows").glob("*.json"))
        self.assertGreaterEqual(len(files), 11)
        for file in files:
            g = json.loads(file.read_text("utf-8"))
            nodes = {n["id"]: n for n in g["nodes"]}
            self.assertEqual(len(nodes), len(g["nodes"]))
            for lid, src, slot, dest, pos, ty in g["links"]:
                out = nodes[src]["outputs"][slot]
                self.assertIn(lid, out["links"])
                self.assertEqual(ty, out["type"])
                self.assertEqual(nodes[dest]["inputs"][pos]["link"], lid)
            for n in nodes.values():
                if n["type"] not in ap.NODE_CLASS_MAPPINGS:
                    continue
                cls = ap.NODE_CLASS_MAPPINGS[n["type"]]
                schema = cls.INPUT_TYPES()["required"]
                self.assertEqual(list(schema), [i["name"] for i in n["inputs"]])
                vals = iter(n["widgets_values"])
                for field in schema.values():
                    if isinstance(field[0], list):
                        self.assertIn(next(vals), field[0])
                    elif field[0] in ("STRING", "INT"):
                        next(vals)
            partner = {"OpenAIGPTImageNodeV2","GeminiNanoBanana3","ByteDanceSeedreamNodeV3"}
            self.assertEqual(sum(n["type"] in partner for n in nodes.values()), int("_API_" in file.name))


if __name__ == "__main__":
    unittest.main()
