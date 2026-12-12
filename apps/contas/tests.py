from django.core.exceptions import ValidationError
from django.db import IntegrityError, transaction
from django.test import TestCase

from .models import FUSO_HORARIO_PADRAO, Usuario


class UsuarioManagerTests(TestCase):
    def test_cria_usuario_com_padroes(self):
        usuario = Usuario.objects.create_user("ana@exemplo.com", "senha-forte-123")

        self.assertEqual(usuario.email, "ana@exemplo.com")
        self.assertEqual(usuario.fuso_horario, FUSO_HORARIO_PADRAO)
        self.assertTrue(usuario.check_password("senha-forte-123"))
        self.assertTrue(usuario.is_active)
        self.assertFalse(usuario.is_staff)
        self.assertFalse(usuario.is_superuser)

    def test_normaliza_o_email_em_minusculas(self):
        usuario = Usuario.objects.create_user("  Ana@EXEMPLO.Com ", "senha-forte-123")

        self.assertEqual(usuario.email, "ana@exemplo.com")

    def test_email_duplicado_com_outra_caixa_e_recusado(self):
        Usuario.objects.create_user("ana@exemplo.com", "senha-forte-123")

        with self.assertRaises(ValidationError):
            Usuario.objects.create_user("Ana@Exemplo.com", "outra-senha-456")

    def test_banco_recusa_email_duplicado_mesmo_sem_validacao(self):
        Usuario.objects.create_user("ana@exemplo.com", "senha-forte-123")

        with self.assertRaises(IntegrityError), transaction.atomic():
            Usuario.objects.bulk_create([Usuario(email="ANA@exemplo.com")])

    def test_email_com_acento_e_recusado(self):
        """O Django só aceita e-mails ASCII no início; assim a colação do banco não os confunde."""
        with self.assertRaises(ValidationError):
            Usuario.objects.create_user("josé@exemplo.com", "senha-forte-123")

    def test_email_obrigatorio(self):
        with self.assertRaises(ValueError):
            Usuario.objects.create_user("", "senha-forte-123")

    def test_fuso_horario_invalido_e_recusado(self):
        with self.assertRaises(ValidationError) as erro:
            Usuario.objects.create_user(
                "ana@exemplo.com", "senha-forte-123", fuso_horario="Marte/Olympus"
            )

        self.assertIn("fuso_horario", erro.exception.message_dict)

    def test_fuso_horario_valido_e_aceito(self):
        usuario = Usuario.objects.create_user(
            "ana@exemplo.com", "senha-forte-123", fuso_horario="Europe/Lisbon"
        )

        self.assertEqual(usuario.fuso_horario, "Europe/Lisbon")

    def test_superusuario_tem_as_permissoes(self):
        admin = Usuario.objects.create_superuser("admin@exemplo.com", "senha-forte-123")

        self.assertTrue(admin.is_staff)
        self.assertTrue(admin.is_superuser)

    def test_superusuario_sem_permissoes_e_recusado(self):
        with self.assertRaises(ValueError):
            Usuario.objects.create_superuser("admin@exemplo.com", "x", is_superuser=False)


class ConfiguracaoDoModeloTests(TestCase):
    def test_login_e_por_email(self):
        self.assertEqual(Usuario.USERNAME_FIELD, "email")

    def test_auth_user_model_aponta_para_contas(self):
        from django.conf import settings

        self.assertEqual(settings.AUTH_USER_MODEL, "contas.Usuario")
