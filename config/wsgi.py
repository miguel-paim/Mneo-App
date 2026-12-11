"""Entrada WSGI usada pelo servidor (Alwaysdata). Em produção, usa os settings de produção."""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings.prod")

application = get_wsgi_application()
