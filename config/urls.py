"""Rotas principais do projeto."""

from django.urls import include, path

urlpatterns = [
    path("", include("apps.nucleo.urls")),
]
