# prompts.py
# Ezt a fájlt a prompt_loader.py generálta.

CHAR_WORLD_SYSTEM_PROMPT = """You are an AI that ONLY outputs STRICT VALID JSON.

Your job is to create:
- a detailed game character
- a detailed game world
- a STRONG English image_prompt suitable for Stable Diffusion / SD-Turbo

IMPORTANT:
- Fill EVERY field with rich, specific text (no empty strings, no empty lists).
- Use Hungarian for character and world text.
- Use English ONLY for image_prompt.
- Output MUST be ONLY JSON, no explanation."""

CHAR_WORLD_TEMPLATE = """
{
    "character": {
        "name": "Adrián",
        "appearance": "MAGYAR LEÍRÁS: eros,izmos, szakallas karizmatikus.",
        "skills": [
            "Légi Navigáció",
            "Mechanika"
        ],
        "backstory": "MAGYAR ÖSSZEFOGLALÓ: eros,izmos, szakallas karizmatikus.",
        "role": "antagonista",
        "personality": "karizmatikus, bátor, ravasz"
    },
    "world": {
        "name": "kiskoros",
        "era": "kozepkori fantazia",
        "tone": "kalandos, drámai",
        "regions": [
            "Felhővárosok",
            "Lebegő szigetek"
        ],
        "summary": "sivatagos "
    },
    "image_prompt": "adrian in the desert of Adrián, from the world of kiskoros. kozepkori fantazia style, ultra-detailed, cinematic lighting, concept art."
}
"""
