import io
import random

from PIL import Image, ImageDraw, ImageFont
from django.core.files.base import ContentFile

PALETTE = [
    (0x4A, 0x90, 0xD9), (0x5C, 0xB8, 0x5C), (0xD9, 0x8A, 0x4A),
    (0x9B, 0x59, 0xB6), (0xE0, 0x5A, 0x5A), (0x2E, 0x9E, 0x8F),
    (0x6B, 0x7B, 0xD9), (0xB5, 0x8A, 0x3D),
]


def generate_avatar(name: str, size: int = 256) -> ContentFile:
    letter = (name or "?").strip()[:1].upper() or "?"
    bg = random.choice(PALETTE)
    img = Image.new("RGB", (size, size), bg)
    draw = ImageDraw.Draw(img)
    try:
        font = ImageFont.truetype("DejaVuSans-Bold.ttf", size // 2)
    except OSError:
        font = ImageFont.load_default()
    bbox = draw.textbbox((0, 0), letter, font=font)
    w, h = bbox[2] - bbox[0], bbox[3] - bbox[1]
    draw.text(((size - w) / 2 - bbox[0], (size - h) / 2 - bbox[1]),
              letter, font=font, fill=(255, 255, 255))
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return ContentFile(
        buf.getvalue(),
        name=f"avatar_{letter}_{random.randint(1000, 9999)}.png",
    )