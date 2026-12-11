"""Desenvolvimento local."""

from .ambiente import ler_booleano, ler_lista
from .base import *  # noqa: F403

DEBUG = ler_booleano("DJANGO_DEBUG", padrao=True)

ALLOWED_HOSTS = ler_lista("DJANGO_ALLOWED_HOSTS", padrao=["localhost", "127.0.0.1"])
