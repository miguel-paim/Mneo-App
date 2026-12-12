from zoneinfo import available_timezones

from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _


def validar_fuso_horario(valor):
    """Aceita só nomes de fuso horário IANA, como America/Sao_Paulo."""
    if valor not in available_timezones():
        raise ValidationError(
            _("“%(valor)s” não é um fuso horário válido."),
            code="fuso_invalido",
            params={"valor": valor},
        )
