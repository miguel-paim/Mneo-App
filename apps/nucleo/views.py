from django.db import Error as ErroDeBanco
from django.db import connection
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_GET


@require_GET
def saude(request):
    """Responde 200 se a aplicação e o banco estão no ar, e 503 se o banco não responde.

    Nunca devolve o texto do erro: ele pode conter dados de conexão.
    """
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            cursor.fetchone()
    except ErroDeBanco:
        return JsonResponse({"status": "indisponivel"}, status=503)
    return JsonResponse({"status": "ok"})


@require_GET
def inicio(request):
    """Página inicial pública."""
    return render(request, "nucleo/inicio.html")
