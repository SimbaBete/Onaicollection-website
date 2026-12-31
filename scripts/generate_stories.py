from pathlib import Path
import json5
import json
import time

import os
from dotenv import load_dotenv
from google import genai
from PIL import Image


project_path = Path(__file__).resolve().parent.parent


file_path = project_path / "works.js"

content = file_path.read_text(encoding="utf-8")


start = content.index("[", content.index("const WORKS"))
end = content.rindex("]") + 1

sculptures = json5.loads(content[start:end])

selected_sculptures = sculptures

output_path = project_path / "sculpture_stories.json"


if output_path.exists():
    with output_path.open("r", encoding="utf-8") as file:
        results = json.load(file)

else:
    results = []

completed_titles = {
    item["title"] for item in results
    if item.get("story")
}


load_dotenv(project_path / ".env")

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

for index, sculpture in enumerate(selected_sculptures, start=1):
    print(f"Proccesing {index}/{len(selected_sculptures)}: {sculpture['title']}")

    if sculpture["title"] in completed_titles:
            print(f"Skipping {sculpture['title']} - story already exists")
            continue
    
    image_path = project_path / sculpture["images"][0]

    image = Image.open(image_path)

    prompt = f"""
    You are an art curator writing for Onai Collection,
    a gallery specializing in hand-carved Shona stone sculptures.

    Write an engaging gallery description for this sculpture.

    Title: {sculpture["title"]}
    Artist: {sculpture.get("sculptor") or "Unknown"}
    Material: {sculpture["material"]}
    Dimensions: {sculpture["dims"]}

    Use the attached photograph to describe the sculpture.

    Requirements:
    -Write between 70 and 100 words.
    -Use an elegant, but natural and accesible tone.
    -Describe distinctive visual features. 
    -Help the reader connect emotionally with the sculpture.
    -Avoid complicated artistic vocabulary 
    -Do not invent facts about the artist or their intensions. 
    -Present symbolic interpretations as possibilities. 
    -Avoid generic sales language and exaggerated claims.
    -Do not use Markdown formatting.
    -Return only the description
    """

    

    try:
        
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=[prompt, image]
        )




        results.append({
            "title": sculpture["title"],
            "material": sculpture["material"],
            "story": response.text
        })

        completed_titles.add(sculpture["title"])

        with output_path.open("w", encoding="utf-8") as file:
             json.dump(results, file, indent=4, ensure_ascii=False)

        print("Story generated and saved successfully")

    except Exception as e:
        print(f"Failed to generate story for {sculpture['title']}: {e}")

        if "429" in str(e) or "RESOURCE_EXHAUSTED" in str(e):
             print("API limit reached. Progress has been saved.")
             break

    time.sleep(5)

output_path = project_path / "sculpture_stories.json"

with output_path.open("w", encoding="utf-8") as file:
    json.dump(results, file, indent=4, ensure_ascii=False)


print(f"Results saved to {output_path}")