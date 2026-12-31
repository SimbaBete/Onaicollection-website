from pathlib import Path
import json5

import os
from dotenv import load_dotenv
from google import genai


project_path = Path(__file__).resolve().parent.parent


file_path = project_path / "works.js"

content = file_path.read_text(encoding="utf-8")


start = content.index("[", content.index("const WORKS"))
end = content.rindex("]") + 1

sculptures = json5.loads(content[start:end])

sculpture = sculptures[27]



from PIL import Image

image_path = project_path / sculpture["images"][0]

image = Image.open(image_path)


load_dotenv(project_path / ".env")

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)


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

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=[prompt, image]
)

print("\n--- Generated Sculpture Story ---\n")
print(response.text)
                                          
                                          