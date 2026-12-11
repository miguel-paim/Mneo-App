from django.apps import AppConfig


class NucleoConfig(AppConfig):
    """O que não pertence a nenhum módulo do negócio: rota de saúde e páginas institucionais."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.nucleo"
    label = "nucleo"
