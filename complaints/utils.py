import random
from django.utils import timezone

def generate_complaint_id():
    return f"PTUT-{timezone.now().year}{random.randint(1000, 9999)}"