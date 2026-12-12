from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from django.db import models
from django.utils import timezone
from django.utils.translation import gettext_lazy as _

from .managers import UsuarioManager
from .validators import validar_fuso_horario

FUSO_HORARIO_PADRAO = "America/Sao_Paulo"


class Usuario(AbstractBaseUser, PermissionsMixin):
    """Usuário do Mneo. O e-mail é o login; não existe nome de usuário."""

    email = models.EmailField(_("e-mail"), unique=True)
    nome = models.CharField(_("nome"), max_length=150, blank=True)
    fuso_horario = models.CharField(
        _("fuso horário"),
        max_length=64,
        default=FUSO_HORARIO_PADRAO,
        validators=[validar_fuso_horario],
    )
    is_active = models.BooleanField(_("ativo"), default=True)
    is_staff = models.BooleanField(_("acesso ao admin"), default=False)
    criado_em = models.DateTimeField(_("criado em"), default=timezone.now)

    objects = UsuarioManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS: list[str] = []

    class Meta:
        verbose_name = _("usuário")
        verbose_name_plural = _("usuários")

    def __str__(self):
        return self.email

    def clean(self):
        super().clean()
        self.email = type(self).objects.normalize_email(self.email)
