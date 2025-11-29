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
        "name": "adrian",
        "appearance": "MAGYAR LEÍRÁS: izmos, eros, szakallas",
        "skills": [
            "ijjak",
            "célás"
        ],
        "backstory": "MAGYAR ÖSSZEFOGLALÓ: sivatagi zsoldos .",
        "role": "antagonista",
        "personality": "karizmatikus, bátor, ravasz"
    },
    "world": {
        "name": "kiskoros",
        "era": "kozepkor",
        "tone": "kalandos, drámai",
        "regions": [
            "sivatag",
            "homokkal teli vilag"
        ],
        "summary": "kopar sivatgi vilag"
    },
    "image_prompt": "sivatagi vilag with adrian from kiskoros. kozepkor style, ultra-detailed, concept art."
}
"""
