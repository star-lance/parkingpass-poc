import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "django_settings")
django.setup()
from parking.models import ParkingPass  # noqa: E402 (import not at top)

valid_pass = ParkingPass.objects.create(is_valid=True)
print(f"Valid pass UUID: {valid_pass.uuid}")

invalid_pass = ParkingPass.objects.create(is_valid=False)
print(f"Invalid pass UUID: {invalid_pass.uuid}")
