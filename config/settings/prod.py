"""Produção no Alwaysdata."""

from .ambiente import exigir, ler_inteiro, ler_lista
from .base import *  # noqa: F403

DEBUG = False

# Obrigatória em produção: sem ela o app não inicia.
exigir("DJANGO_ALLOWED_HOSTS")
ALLOWED_HOSTS = ler_lista("DJANGO_ALLOWED_HOSTS")

# Origens que podem enviar formulários (CSRF). Por padrão, cada host aceito, em HTTPS.
CSRF_TRUSTED_ORIGINS = ler_lista(
    "DJANGO_CSRF_TRUSTED_ORIGINS",
    padrao=[f"https://{host}" for host in ALLOWED_HOSTS if not host.startswith(".")],
)

# O Alwaysdata termina o HTTPS no proxy e repassa a requisição com este cabeçalho.
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_CONTENT_TYPE_NOSNIFF = True
SECURE_REFERRER_POLICY = "same-origin"

# HSTS faz o navegador exigir HTTPS neste domínio pelo tempo informado e é difícil de desfazer.
# Começa desligado (0); suba o valor em etapas depois de confirmar que o HTTPS funciona.
SECURE_HSTS_SECONDS = ler_inteiro("DJANGO_HSTS_SECONDS", padrao=0)
SECURE_HSTS_INCLUDE_SUBDOMAINS = False
SECURE_HSTS_PRELOAD = False
