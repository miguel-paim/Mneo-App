from django.apps import AppConfig


class ContasConfig(AppConfig):
    """Contas de usuário: modelo de usuário, cadastro, login e perfil."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.contas"
    label = "contas"
