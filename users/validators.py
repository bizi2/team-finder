import re
from django.core.exceptions import ValidationError

PHONE_RE = re.compile(r"^(?:\+7|8)\d{10}$")


def normalize_phone(value: str) -> str:
    if not value:
        raise ValidationError("Телефон обязателен")
    cleaned = re.sub(r"[\s\-()]", "", value)
    if not PHONE_RE.match(cleaned):
        raise ValidationError("Формат: 8XXXXXXXXXX или +7XXXXXXXXXX")
    if cleaned.startswith("8"):
        cleaned = "+7" + cleaned[1:]
    return cleaned