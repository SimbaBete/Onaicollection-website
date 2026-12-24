from pathlib import Path
import json5

file_path = Path(__file__).resolve().parent.parent / "works.js"

content = file_path.read_text(encoding="utf-8")


start = content.index("[", content.index("const WORKS"))
end = content.rindex("]") + 1


array_content = content[start:end]


sculptures = json5.loads(array_content)


print(f"Total sculptures: {len(sculptures)}")


for sculpture in sculptures:
    print(f'{sculpture["title"]} - {sculpture["price"]}')


available_sculptures = []
sold_sculptures = []

for sculpture in sculptures:
    if "SOLD" in sculpture["price"].upper():
        sold_sculptures.append(sculpture)
    else:
        available_sculptures.append(sculpture)


print("\n--- Collection Summary ---")
print(f"Total sculptures: {len(sculptures)}")
print(f"Available sculptures: {len(available_sculptures)}")
print(f"Sold sculptures: {len(sold_sculptures)}")


required_fields = [
    "title",
    "material",
    "dims",
    "sculptor",
    "price",
    "images"
]

print("\n--- Missing Information ---")

missing_count = 0

for sculpture in sculptures:
    for field in required_fields:
        if not sculpture.get(field):
            print(f'{sculpture.get("title", "Unknown")}: Missing {field}')
            missing_count += 1

print(f"Total missing fields: {missing_count}")


project_folder = file_path.parent

print("\n--- Image Validation ---")

missing_images = 0

for sculpture in sculptures:
    for image in sculpture.get("images", []):
        image_path = project_folder / image

        if not image_path.is_file():
            print(f'Missing image: {image}')
            missing_images += 1

print(f"Total missing images: {missing_images}")