import unittest
from pathlib import Path

from character.identity_recipe import load_recipe, recipe_sha256

ROOT = Path(__file__).resolve().parents[1]


class Character002RecipeTests(unittest.TestCase):
    def test_character_002_is_a_valid_separate_male_recipe(self):
        recipe = load_recipe(ROOT / "character" / "recipes" / "character_002.json")
        self.assertEqual(recipe["character_id"], "character_002")
        self.assertEqual(recipe["source"], "manual_parameters")
        self.assertEqual(recipe["macros"]["gender"], 1.0)
        self.assertEqual(
            recipe["macros"]["race"],
            {"african": 1.0, "asian": 0.0, "caucasian": 0.0},
        )

    def test_character_002_differs_from_demo_control(self):
        c002 = load_recipe(ROOT / "character" / "recipes" / "character_002.json")
        demo = load_recipe(ROOT / "character" / "recipes" / "demo_a.json")
        self.assertNotEqual(c002["character_id"], demo["character_id"])
        self.assertNotEqual(recipe_sha256(c002), recipe_sha256(demo))

    def test_character_002_recipe_hash_is_stable(self):
        recipe = load_recipe(ROOT / "character" / "recipes" / "character_002.json")
        self.assertEqual(recipe_sha256(recipe), recipe_sha256(dict(recipe)))


if __name__ == "__main__":
    unittest.main()
