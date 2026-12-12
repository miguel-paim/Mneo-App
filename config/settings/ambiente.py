"""Leitura das variáveis de ambiente, com falha imediata e clara quando falta uma."""

import os

from django.core.exceptions import ImproperlyConfigured

VALORES_VERDADEIROS = {"1", "true", "sim", "yes", "on"}
VALORES_FALSOS = {"0", "false", "nao", "não", "no", "off", ""}


def exigir(nome: str) -> str:
    """Devolve o valor da variável ou interrompe a inicialização dizendo qual falta."""
    valor = os.environ.get(nome, "").strip()
    if not valor:
        raise ImproperlyConfigured(
            f"A variável de ambiente {nome} é obrigatória e não foi definida. "
            "Veja o arquivo .env.example."
        )
    return valor


def ler_booleano(nome: str, padrao: bool) -> bool:
    """Lê uma variável sim/não. Um valor que não é reconhecido interrompe a inicialização."""
    bruto = os.environ.get(nome)
    if bruto is None:
        return padrao
    valor = bruto.strip().lower()
    if valor in VALORES_VERDADEIROS:
        return True
    if valor in VALORES_FALSOS:
        return False
    raise ImproperlyConfigured(f"A variável de ambiente {nome} deve ser true ou false.")


def ler_lista(nome: str, padrao: list[str] | None = None) -> list[str]:
    """Lê uma lista separada por vírgulas, ignorando espaços e itens vazios."""
    bruto = os.environ.get(nome)
    if bruto is None:
        return list(padrao or [])
    return [item.strip() for item in bruto.split(",") if item.strip()]


def ler_texto(nome: str, padrao: str) -> str:
    """Lê uma variável de texto; se não existir ou estiver vazia, usa o padrão."""
    return os.environ.get(nome, "").strip() or padrao


def ler_inteiro(nome: str, padrao: int) -> int:
    """Lê uma variável numérica. Um valor que não é número interrompe a inicialização."""
    bruto = os.environ.get(nome, "").strip()
    if not bruto:
        return padrao
    try:
        return int(bruto)
    except ValueError:
        raise ImproperlyConfigured(f"A variável de ambiente {nome} deve ser um número.") from None
