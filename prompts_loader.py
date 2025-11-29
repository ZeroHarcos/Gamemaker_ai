# prompt_loader.py

import json
import sys
import copy  # <--- deep copy import

# --- Rögzített Rendszer Prompt és Template Struktúra ---

CHAR_WORLD_SYSTEM_PROMPT = """
You are an AI that ONLY outputs STRICT VALID JSON.

Your job is to create:
- a detailed game character
- a detailed game world
- a STRONG English image_prompt suitable for Stable Diffusion / SD-Turbo

IMPORTANT:
- Fill EVERY field with rich, specific text (no empty strings, no empty lists).
- Use Hungarian for character and world text.
- Use English ONLY for image_prompt.
- Output MUST be ONLY JSON, no explanation.
"""

CHAR_WORLD_TEMPLATE_BASE = {
    "character": {
        "name": "",
        "appearance": "",
        "skills": [],
        "backstory": "",
        "role": "",
        "personality": ""
    },
    "world": {
        "name": "",
        "era": "",
        "tone": "",
        "regions": [],
        "summary": ""
    },
    "image_prompt": "A detailed cinematic portrait of the character, full body, ultra-detailed, dramatic lighting, 4K, realistic, concept art, dynamic pose, [Character Name] from [World Name], [Role], [Appearance description], [Atmosphere/Tone] atmosphere. Steampunk."
}

# --- Fő Logika ---
def generate_prompts_file():
    print("--- ⚙️ Prompt Loader Indítása ⚙️ ---")
    print("Kérlek, add meg az új karakter és világ részleteit magyarul.")
    print("Ezek az adatok a 'prompts.py' fájlba kerülnek a generáláshoz.")

    # --- Felhasználói Input ---
    print("\n--- Karakter Adatok ---")
    char_name = input("Karakter neve (pl. Zephyr Kapitány): ")
    char_role = input("Karakter szerepe (pl. főhős, antagonista): ")
    char_summary = input("Karakter külseje és háttértörténete rövid összefoglalva: ")

    print("\n--- Világ Adatok ---")
    world_name = input("Világ neve (pl. Aetherion): ")
    world_era = input("Korszak (pl. gőzpunk jövő, középkori fantázia): ")
    world_summary = input("Világ összefoglalása (pl. Lebegő szigetek és gőzgépek uralják az eget): ")

    base_image_prompt = input("\nKép prompt alapja (angolul, pl. steampunk air pirate): ")

    # --- Template frissítése (mély másolattal) ---
    modified_template = copy.deepcopy(CHAR_WORLD_TEMPLATE_BASE)

    modified_template["character"]["name"] = char_name
    modified_template["character"]["role"] = char_role
    modified_template["character"]["appearance"] = f"MAGYAR LEÍRÁS: {char_summary}."
    modified_template["character"]["backstory"] = f"MAGYAR ÖSSZEFOGLALÓ: {char_summary}."
    modified_template["character"]["personality"] = "karizmatikus, bátor, ravasz"
    modified_template["character"]["skills"] = ["Légi Navigáció", "Mechanika"]

    modified_template["world"]["name"] = world_name
    modified_template["world"]["era"] = world_era
    modified_template["world"]["summary"] = world_summary
    modified_template["world"]["tone"] = "kalandos, drámai"
    modified_template["world"]["regions"] = ["Felhővárosok", "Lebegő szigetek"]

    modified_template["image_prompt"] = f"{base_image_prompt} of {char_name}, from the world of {world_name}. {world_era} style, ultra-detailed, cinematic lighting, concept art."

    # --- JSON string formázása ---
    template_json_string = json.dumps(modified_template, indent=4, ensure_ascii=False)

    # --- Fájl generálása / felülírás ---
    file_content = f"""# prompts.py
# Ezt a fájlt a prompt_loader.py generálta.

CHAR_WORLD_SYSTEM_PROMPT = \"\"\"{CHAR_WORLD_SYSTEM_PROMPT.strip()}\"\"\"

CHAR_WORLD_TEMPLATE = \"\"\"
{template_json_string}
\"\"\"
"""

    try:
        # 'w' mód biztosítja a felülírást
        with open("prompts.py", "w", encoding="utf-8") as f:
            f.write(file_content)

        print("\n✅ Sikeresen generált / felülírt prompts.py fájl!")
        print(f"   Karakter: {char_name}")
        print(f"   Világ: {world_name}")
        print("\nMost futtasd a 'main.py'-t a részletes AI generáláshoz és a kép létrehozásához.")

    except IOError as e:
        print(f"\nHiba történt a fájl írása közben: {e}", file=sys.stderr)


if __name__ == "__main__":
    generate_prompts_file()
