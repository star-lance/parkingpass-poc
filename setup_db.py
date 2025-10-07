import os
import django
from django.core.management import call_command

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "django_settings")
django.setup()

call_command("migrate", "--run-syncdb")
print("Database setup complete!")
