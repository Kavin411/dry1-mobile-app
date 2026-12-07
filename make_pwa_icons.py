# Run once in a folder that has your logo:   python make_pwa_icons.py
# Makes icons/icon-192.png, icons/icon-512.png, icons/icon-maskable-512.png from Dry1_Logo.png
from PIL import Image
import os

SRC = next((f for f in ["Dry1_Logo.png", "logo.webp", "logo.png"] if os.path.exists(f)), None)
if not SRC:
    raise SystemExit("Logo file (Dry1_Logo.png) not found in this folder.")

os.makedirs("icons", exist_ok=True)
logo = Image.open(SRC).convert("RGBA")

# background colour = the logo's own corner colour (so the black logo box blends in); white if transparent
corner = logo.getpixel((0, 0))
bg = (255, 255, 255, 255) if corner[3] < 250 else corner[:3] + (255,)

def make(size, fill_ratio, name):
    canvas = Image.new("RGBA", (size, size), bg)
    box = int(size * fill_ratio)
    l = logo.copy()
    l.thumbnail((box, box))
    canvas.paste(l, ((size - l.width) // 2, (size - l.height) // 2), l)
    canvas.convert("RGB").save(os.path.join("icons", name), optimize=True)

make(192, 0.86, "icon-192.png")
make(512, 0.86, "icon-512.png")
make(512, 0.60, "icon-maskable-512.png")     # extra padding = safe zone for round/squircle masks
print("Done -> icons/icon-192.png, icon-512.png, icon-maskable-512.png")
