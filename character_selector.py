import os, json

DIR   = os.path.dirname(__file__)
with open(os.path.join(DIR, "characters.json"), encoding="utf-8")  as f: CHARAS = json.load(f)
with open(os.path.join(DIR, "actions.json"),   encoding="utf-8")  as f: ACTIONS = json.load(f)

CHARA_MAP  = {c["name"]: c for c in CHARAS}
ACTION_MAP = {a["name"]: a for a in ACTIONS}

class CharacterSelector:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "character": (list(CHARA_MAP.keys()), {"default": CHARAS[0]["name"]}),
                "action":    (list(ACTION_MAP.keys()), {"default": "default"}),
            }
        }

    RETURN_TYPES = ("STRING",)     # 只留一个正向词
    RETURN_NAMES = ("positive",)
    FUNCTION = "get_prompt"
    CATEGORY = "conditioning"

    def get_prompt(self, character, action):
        char = CHARA_MAP[character]
        act  = ACTION_MAP[action]
        return (act["positive"].replace("{character}", char["positive"]),)

NODE_CLASS_MAPPINGS = {"CharacterSelector": CharacterSelector}
NODE_DISPLAY_NAME_MAPPINGS = {"CharacterSelector": "Character Selector (positive only)"}