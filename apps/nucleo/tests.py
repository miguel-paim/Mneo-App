import os
import re
import subprocess
import sys
from unittest import mock

from django.conf import settings
from django.db import OperationalError
from django.test import SimpleTestCase, TestCase
from django.urls import reverse


class InicioTests(SimpleTestCase):
    def test_pagina_inicial_responde_200_em_pt_br_com_um_unico_h1(self):
        resposta = self.client.get(reverse("nucleo:inicio"))
        html = resposta.content.decode()

        self.assertEqual(resposta.status_code, 200)
        self.assertIn('<html lang="pt-BR">', html)
        self.assertEqual(len(re.findall(r"<h1[\s>]", html)), 1)
        self.assertEqual(len(re.findall(r"<main[\s>]", html)), 1)

    def test_pagina_inicial_carrega_o_css_do_proprio_app(self):
        html = self.client.get(reverse("nucleo:inicio")).content.decode()

        self.assertIn("/static/css/app.css", html)


class RecursosExternosTests(SimpleTestCase):
    """O app não carrega nada de terceiros em tempo de execução (AGENTS.md, regra de front-end)."""

    def test_templates_nao_referenciam_enderecos_externos(self):
        padrao = re.compile(r"""(?:src|href|action)\s*=\s*["']\s*(?:https?:)?//""", re.IGNORECASE)
        arquivos = [
            *settings.BASE_DIR.glob("templates/**/*.html"),
            *settings.BASE_DIR.glob("apps/*/templates/**/*.html"),
        ]

        self.assertTrue(arquivos)
        for arquivo in arquivos:
            self.assertIsNone(padrao.search(arquivo.read_text(encoding="utf-8")), arquivo)

    def test_css_compilado_nao_carrega_recursos_externos(self):
        css = (settings.BASE_DIR / "static" / "css" / "app.css").read_text(encoding="utf-8")

        self.assertIsNone(re.search(r"""url\(\s*["']?(?:https?:)?//""", css))
        self.assertIsNone(re.search(r"""@import\s+(?:url\()?\s*["']?(?:https?:)?//""", css))

    def test_css_compilado_traz_os_tokens_do_design(self):
        css = (settings.BASE_DIR / "static" / "css" / "app.css").read_text(encoding="utf-8")

        for token in ("--color-primaria", "--color-em-breve", "--font-display", "--font-texto"):
            self.assertIn(token, css)


class SaudeTests(TestCase):
    def test_responde_ok(self):
        resposta = self.client.get(reverse("nucleo:saude"))

        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(resposta.json(), {"status": "ok"})

    def test_responde_503_quando_o_banco_esta_fora_sem_expor_o_erro(self):
        erro = OperationalError("Access denied for user 'mneo'@'localhost' (using password: YES)")
        with mock.patch("apps.nucleo.views.connection.cursor", side_effect=erro):
            resposta = self.client.get(reverse("nucleo:saude"))

        self.assertEqual(resposta.status_code, 503)
        self.assertEqual(resposta.json(), {"status": "indisponivel"})
        self.assertNotIn("Access denied", resposta.content.decode())
        self.assertNotIn("mneo", resposta.content.decode())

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

    def test_producao_confia_so_no_proprio_dominio_e_protege_cookies(self):
        resultado = self._iniciar_django(
            "config.settings.prod",
            DJANGO_SECRET_KEY="teste",
            DJANGO_ALLOWED_HOSTS="mneo-app.alwaysdata.net",
            codigo=(
                "from django.conf import settings as s;"
                "print(s.CSRF_TRUSTED_ORIGINS, s.SECURE_SSL_REDIRECT, "
                "s.SESSION_COOKIE_SECURE, s.CSRF_COOKIE_SECURE, s.SECURE_HSTS_SECONDS)"
            ),
        )

        self.assertEqual(resultado.returncode, 0, resultado.stderr)
        self.assertEqual(
            resultado.stdout.strip(),
            "['https://mneo-app.alwaysdata.net'] True True True 0",
        )
