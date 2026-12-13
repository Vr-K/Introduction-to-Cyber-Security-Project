# admin.py

from django.apps import AppConfig


class CybersecConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "polls"

# App configuration/metadata (name, verbose name). Auto-generated; you rarely touch it unless customizing app startup.