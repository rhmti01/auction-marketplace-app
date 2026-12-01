import os
from pathlib import Path

from django.core.exceptions import ImproperlyConfigured

from .settings import *


demo_database = os.environ.get("DEMO_DATABASE_NAME")
demo_media = os.environ.get("DEMO_MEDIA_ROOT")
if not demo_database:
    raise ImproperlyConfigured("DEMO_DATABASE_NAME must identify the intended demo database.")
if demo_database == DATABASES["default"]["NAME"] and os.environ.get("DEMO_ALLOW_DEFAULT_DATABASE") != "1":
    raise ImproperlyConfigured("Explicit opt-in is required to use the default database.")
if not demo_media:
    raise ImproperlyConfigured("DEMO_MEDIA_ROOT must name a separate media directory.")
demo_media_path = Path(demo_media).resolve()
default_media_path = Path(MEDIA_ROOT).resolve()
if demo_media_path == default_media_path or default_media_path in demo_media_path.parents:
    raise ImproperlyConfigured("DEMO_MEDIA_ROOT must be separate from the default media directory.")
DATABASES["default"]["NAME"] = demo_database
MEDIA_ROOT = demo_media_path
