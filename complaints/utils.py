import secrets
from django.utils import timezone

def generate_complaint_id():
    # secrets.randbelow is cryptographically secure
    return f"PTUT-{timezone.now().year}{secrets.randbelow(9000) + 1000}"