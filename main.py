import torch
import json
import re
from transformers import AutoTokenizer, AutoModelForCausalLM, pipeline
from diffusers import AutoPipelineForText2Image
from prompts import CHAR_WORLD_SYSTEM_PROMPT, CHAR_WORLD_TEMPLATE


TEXT_DEVICE = "cpu"  
IMAGE_DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

print(f"TEXT DEVICE  : {TEXT_DEVICE}")
print(f"IMAGE DEVICE : {IMAGE_DEVICE}")


def extract_json(text: str) -> dict:
    """
    Kivágja az első { ... } blokkot és visszaadja dict-ként.
    Minden extra szöveget eldob.
    """
    match = re.search(r'\{.*\}', text, re.DOTALL)
    if not match:
        raise ValueError("JSON not found in the text")
    json_str = match.group(0)
    return json.loads(json_str)


TEXT_MODEL = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"

print("Loading text model on CPU...")
tokenizer = AutoTokenizer.from_pretrained(TEXT_MODEL)
model = AutoModelForCausalLM.from_pretrained(
    TEXT_MODEL,
    torch_dtype=torch.float32,
).to(TEXT_DEVICE)

generator = pipeline(
    "text-generation",
    model=model,
    tokenizer=tokenizer,
    max_new_tokens=1024,  
    temperature=0.7,
    device=0 if TEXT_DEVICE == "cuda" else -1,
)

def generate_character_world(idea: str) -> dict:
    prompt = f"""
{CHAR_WORLD_SYSTEM_PROMPT}

User game idea (Hungarian): "{idea}"

Write rich, detailed content for EVERY field.
Do NOT leave any field empty. Do NOT remove fields.

Return ONLY JSON in EXACTLY this format:

{CHAR_WORLD_TEMPLATE}
"""
    output = generator(prompt)[0]["generated_text"]
    try:
        data = extract_json(output)
        return data
    except json.JSONDecodeError as e:
        print("Hiba a JSON feldolgozásában:", e)
        print("Raw output:")
        print(output)
        raise


print("Loading SD Turbo...")
pipe = AutoPipelineForText2Image.from_pretrained(
    "stabilityai/sd-turbo",
    torch_dtype=torch.float32
)
pipe = pipe.to(IMAGE_DEVICE)

def generate_image(prompt: str, output: str = "output.png"):
    image = pipe(
        prompt,
        num_inference_steps=8,
        guidance_scale=0.0,
        height=512,
        width=512,
    ).images[0]
    image.save(output)
    return output


def main():
    print("=== GameMaker AI (SD Turbo Edition) ===")
    idea = input("keszen alssz a kepre? (nyomj Entert): ")

    print("\n[1/2] Generating character + world (CPU)...")
    data = generate_character_world(idea)

    print("\n--- CHARACTER ---")
    print(json.dumps(data["character"], indent=2, ensure_ascii=False))

    print("\n--- WORLD ---")
    print(json.dumps(data["world"], indent=2, ensure_ascii=False))

    character = data["character"]
    world = data["world"]

    final_image_prompt = (
        f"{data['image_prompt']} "
        f"Game character from a video game. "
        f"World: {world['name']}, {world['era']}, {world['tone']}. "
        f"Appearance: {character['appearance']}. "
        f"Personality: {character['personality']}. "
        f"World summary: {world['summary']}."
    )

    print("\n--- FINAL IMAGE PROMPT ---")
    print(final_image_prompt)

    print("\n[2/2] Generating image...")
    output_path = generate_image(final_image_prompt)
    print(f"Kép elkészült: {output_path}")

if __name__ == "__main__":
    main()
