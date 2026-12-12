from django.contrib.auth.models import BaseUserManager


class UsuarioManager(BaseUserManager):
    """Cria usuários que entram com e-mail, nunca com nome de usuário."""

    use_in_migrations = True

    def _criar(self, email, password, **campos):
        if not email:
            raise ValueError("O e-mail é obrigatório.")
        usuario = self.model(email=self.normalize_email(email), **campos)
        usuario.set_password(password)
        usuario.full_clean(exclude=["password"])
        usuario.save(using=self._db)
        return usuario

    def create_user(self, email, password=None, **campos):
        campos.setdefault("is_staff", False)
        campos.setdefault("is_superuser", False)
        return self._criar(email, password, **campos)

    def create_superuser(self, email, password=None, **campos):
        campos.setdefault("is_staff", True)
        campos.setdefault("is_superuser", True)
        if not campos["is_staff"] or not campos["is_superuser"]:
            raise ValueError("Um superusuário precisa de is_staff=True e is_superuser=True.")
        return self._criar(email, password, **campos)

    def normalize_email(self, email):
        """Guarda o e-mail todo em minúsculas: Ana@x.com e ana@x.com são a mesma conta."""
        return super().normalize_email(email).strip().lower() if email else email
