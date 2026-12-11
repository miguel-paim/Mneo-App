"""Produção no Alwaysdata."""

from .ambiente import exigir, ler_lista
from .base import *  # noqa: F403

DEBUG = False

# Obrigatória em produção: sem ela o app não inicia.
exigir("DJANGO_ALLOWED_HOSTS")
ALLOWED_HOSTS = ler_lista("DJANGO_ALLOWED_HOSTS")

# O Alwaysdata termina o HTTPS no proxy e repassa a requisição com este cabeçalho.
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_CONTENT_TYPE_NOSNIFF = True
SECURE_REFERRER_POLICY = "same-origin"
