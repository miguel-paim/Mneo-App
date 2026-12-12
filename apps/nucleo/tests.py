import os
import subprocess
import sys

from django.conf import settings
from django.test import SimpleTestCase
from django.urls import reverse


class SaudeTests(SimpleTestCase):
    def test_responde_ok(self):
        resposta = self.client.get(reverse("nucleo:saude"))

        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(resposta.json(), {"status": "ok"})

    def test_recusa_metodo_que_nao_e_get(self):
        resposta = self.client.post(reverse("nucleo:saude"))

        self.assertEqual(resposta.status_code, 405)


class ConfiguracaoTests(SimpleTestCase):
    def _iniciar_django(self, settings_modulo, codigo="", **variaveis):
        """Inicia o Django num processo separado, com um ambiente controlado."""
        ambiente = {
            chave: valor for chave, valor in os.environ.items() if not chave.startswith("DJANGO_")
        }
        ambiente.update(DJANGO_DB_NAME="x", DJANGO_DB_USER="x", DJANGO_DB_PASSWORD="x")
        ambiente.update(variaveis)
        ambiente["DJANGO_SETTINGS_MODULE"] = settings_modulo
        return subprocess.run(
            [sys.executable, "-c", "import django; django.setup()\n" + codigo],
            cwd=settings.BASE_DIR,
            env=ambiente,
            capture_output=True,
            text=True,
            timeout=60,
        )

    def test_sem_secret_key_nao_inicia_e_diz_qual_variavel_falta(self):
        resultado = self._iniciar_django("config.settings.dev")

        self.assertNotEqual(resultado.returncode, 0)
        self.assertIn("DJANGO_SECRET_KEY", resultado.stderr)

    def test_producao_sem_allowed_hosts_nao_inicia(self):
        resultado = self._iniciar_django("config.settings.prod", DJANGO_SECRET_KEY="teste")

        self.assertNotEqual(resultado.returncode, 0)
        self.assertIn("DJANGO_ALLOWED_HOSTS", resultado.stderr)

    def test_producao_desliga_debug(self):
        resultado = self._iniciar_django(
            "config.settings.prod",
            DJANGO_SECRET_KEY="teste",
            DJANGO_ALLOWED_HOSTS="mneo-app.alwaysdata.net",
            DJANGO_DEBUG="true",
            codigo="from django.conf import settings; print(settings.DEBUG)",
        )

        self.assertEqual(resultado.returncode, 0, resultado.stderr)
        self.assertEqual(resultado.stdout.strip(), "False")
