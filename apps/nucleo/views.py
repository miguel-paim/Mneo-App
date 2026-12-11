from django.http import JsonResponse
from django.views.decorators.http import require_GET


@require_GET
def saude(request):
    """Responde se a aplicação está no ar. Não consulta o banco."""
    return JsonResponse({"status": "ok"})
