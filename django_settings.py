import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SECRET_KEY = "dev-secret-key-change-in-production"

INSTALLED_APPS = ["django.contrib.contenttypes", "django.contrib.auth", "parking"]

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": os.path.join(BASE_DIR, "parking_passes.db"),
    }
}

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [],
        },
    },
]

USE_TZ = True

ROOT_URLCONF = "urls"

ALLOWED_HOSTS = ["*"]

APPEND_SLASH = True

DEBUG = True
