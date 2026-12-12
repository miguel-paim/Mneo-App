# Diário 01-02 · MariaDB local e modelo de usuário próprio

- **Data:** 2026-12-11
- **Agente:** Claude (claude-sonnet-5-5), sessão na nuvem a pedido do desenvolvedor
- **Branch:** iteracao/01-02-mariadb-usuario
- **Estado final:** Em revisão

## Resumo

O projeto agora se conecta a um MariaDB por variáveis de ambiente e tem a app `contas` com o model `Usuario`, que entra por e-mail e não tem nome de usuário. A primeira migração do projeto cria essa tabela. O desenvolvedor instalou o MariaDB 11.8.10 no PC e criou o banco `mneo` e o usuário `mneo`. Minha verificação foi feita num MariaDB 10.11.14, a única versão que consegui instalar no ambiente da sessão; a confirmação na 11.8 veio do PC do desenvolvedor (seção «Revisão manual do desenvolvedor, resultado»).

## Arquivos criados ou modificados

| Arquivo | Mudança |
| :------ | :------ |
| `pyproject.toml`, `uv.lock` | Dependência `mysqlclient` 2.3.2 (aprovada) |
| `config/settings/base.py` | `DATABASES` com `django.db.backends.mysql`, `utf8mb4`, dados do ambiente; `apps.contas` instalada; `AUTH_USER_MODEL = "contas.Usuario"` |
| `config/settings/ambiente.py` | Novas `ler_texto` e `ler_inteiro` |
| `.env.example` | Variáveis `DJANGO_DB_NAME`, `USER`, `PASSWORD`, `HOST`, `PORT`; o comando sugerido para gerar a chave passou a `secrets.token_urlsafe(50)` |
| `apps/contas/models.py`, `managers.py`, `validators.py`, `admin.py`, `apps.py` | Model `Usuario`, `UsuarioManager`, validação do fuso horário e registro no admin |
| `apps/contas/migrations/0001_initial.py` | Primeira migração do projeto |
| `apps/contas/tests.py` | 12 testes do model e do manager |
| `apps/nucleo/tests.py` | Os testes de configuração passam a definir as variáveis do banco, que agora são obrigatórias |
| Documentos de planejamento | Iteração, registro e este diário |

### Para que serve cada peça

- **`mysqlclient`:** é o "tradutor" entre o Django e o MariaDB.
- **`AbstractBaseUser` + `PermissionsMixin`:** dão ao `Usuario` senha com hash, login e permissões do Django, sem trazer o campo de nome de usuário.
- **`UsuarioManager`:** o Django cria usuários por ele (`create_user`, `create_superuser`). O nosso guarda o e-mail em minúsculas e valida tudo antes de salvar.
- **Por que agora:** trocar o modelo de usuário depois da primeira migração obrigaria a reconstruir o banco. Por isso ele vem antes de qualquer outra tabela.

## Verificação

Contra o MariaDB **10.11.14** do ambiente da sessão (`SELECT VERSION();`):

- `check`: "System check identified no issues (0 silenced)."
- `test`: 17 testes, todos OK (5 anteriores e 12 novos). O Django criou e apagou o banco `test_mneo`.
- `migrate` no banco local da sessão e `showmigrations contas`: `[X] 0001_initial`.
- `sqlmigrate contas 0001`: cria `contas_usuario` com `email varchar(254) NOT NULL UNIQUE`, mais as tabelas de grupos e permissões; sem `DROP` nem `ALTER` de tabelas existentes.
- `SHOW CREATE TABLE contas_usuario`: `ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci`.
- `createsuperuser` num terminal simulado: o primeiro campo pedido é `E-mail:`, sem nome de usuário.
- `ruff check` e `ruff format --check`: sem pendências.

## Migrações

- `contas.0001_initial`: cria `Usuario` e as tabelas de grupos e permissões. Revisada com `sqlmigrate`. Reversão: antes de existir produção, apagar o banco local e rodar `migrate` de novo.

## Critérios de aceitação

- [x] `check` sem erros com o MariaDB configurado (10.11.14 na sessão; `check` também sem erros no PC, na 11.8.10).
- [x] `showmigrations` mostra `0001_initial` de `contas` aplicada (banco da sessão).
- [x] `test apps.contas` passa, com os testes de e-mail duplicado e de fuso inválido (12 de 12).
- [x] `createsuperuser` pede e-mail: no PC do desenvolvedor, o primeiro campo foi `E-mail:`; o comando recusou um e-mail já cadastrado (`That e-mail is already taken.`), o que mostra que o superusuário já existia no banco `mneo`.
- [x] `settings.AUTH_USER_MODEL` vale `"contas.Usuario"` (`ConfiguracaoDoModeloTests`).

## Diferenças entre o planejado e o encontrado

- **Versão do banco:** o ambiente da sessão só instala o MariaDB 10.11. As regras do projeto pedem 11.8 sempre. Esta é a razão de o resultado no PC valer mais que o meu.
- **E-mail em minúsculas:** o plano falava em normalizar só o domínio. Guardar o e-mail inteiro em minúsculas é mais simples e dá a mesma regra da especificação (`Ana@Exemplo.com` e `ana@exemplo.com` são a mesma conta). Se um dia isso for um problema, muda na `normalize_email` do manager.
- **Teste do e-mail com acento:** o plano previa um teste de duplicado com acento. O Django recusa e-mails como `josé@exemplo.com`, então o teste virou «e-mail com acento é recusado»; o risco de colação some junto.
- **Variáveis do banco obrigatórias:** `DJANGO_DB_NAME`, `USER` e `PASSWORD` agora são exigidas por todos os settings, inclusive em testes de configuração e no `check --deploy`.
- **`.env.example`:** troquei o comando de gerar a chave. O anterior produzia chaves com muitos símbolos, difíceis de copiar sem erro.

## Revisão manual do desenvolvedor, resultado

No PC do desenvolvedor (Windows 11, MariaDB 11.8.10, Python 3.12.4):

- `check`: sem erros.
- `test`: 17 testes OK, com o banco de teste criado e apagado sem erro.
- `migrate`: «No migrations to apply», isto é, as migrações já estavam aplicadas no banco `mneo`.
- `createsuperuser`: pede `E-mail:`.
- O `mysqlclient` instalou e conectou no Windows sem compilar nada.
- Dificuldade encontrada: uma primeira tentativa falhou com `Access denied for user 'mneo'@'localhost'`, porque a senha do `.env` era diferente da gravada no MariaDB. Foi resolvida com `ALTER USER`. O comando `mariadb` não está no caminho do Windows depois da instalação, então a conferência de versão foi feita no cliente gráfico do MariaDB (`SELECT VERSION();` = `11.8.10-MariaDB`).

## Roteiro da revisão manual

No PC, na branch `iteracao/01-02-mariadb-usuario`:

1. `git fetch`, `git switch iteracao/01-02-mariadb-usuario` e `uv sync`.
2. No `.env`, acrescente `DJANGO_DB_NAME=mneo`, `DJANGO_DB_USER=mneo` e `DJANGO_DB_PASSWORD=` com a senha do usuário `mneo`.
3. `uv run --env-file .env python manage.py check` e `... test`: devem terminar sem erros, com 17 testes OK.
4. `uv run --env-file .env python manage.py migrate` (aplica no seu banco local) e `... showmigrations contas`: deve mostrar `[X] 0001_initial`.
5. `uv run --env-file .env python manage.py createsuperuser`: deve pedir **E-mail**, não nome de usuário.
6. No cliente do MariaDB, `USE mneo; SELECT VERSION();` deve mostrar `11.8.x`.

## Decisões tomadas

- `mysqlclient` aprovado pelo desenvolvedor (GPL-2.0, usado como biblioteca, sem alteração). Isso é uma leitura prática, não um parecer jurídico; se houver dúvida, a alternativa é o PyMySQL (MIT), que exigiria mudar o RDA-010.
- O `is_active` do usuário vale `True` por padrão. A regra «só entra quem confirmou o e-mail» é da Épica 02.

## Pendências e riscos

- A proposta P-001 (carregar o `.env` com `--env-file` nos comandos do `AGENTS.md`) segue pendente de decisão.

## Revisão

- **Resultado frente ao objetivo:** cumprido, verificado na 10.11 da sessão e na 11.8.10 do PC do desenvolvedor.
- **O que aprendemos:** o que o Django aceita como e-mail (só ASCII no início) já elimina o risco de colação que a iteração temia.
- **O que muda para o que vem a seguir:** o guia de instalação para Windows deveria avisar que o comando `mariadb` não fica no PATH e que a senha do banco precisa ser igual no `.env` e no MariaDB. A 01-04 precisa criar o banco no Alwaysdata e passar `DJANGO_DB_*` ao servidor; a Épica 02 reaproveita o `Usuario` e acrescenta a confirmação de e-mail.

## Commit sugerido

`Épica 1 - Iteração 01-02: conecta ao MariaDB e cria o modelo de usuário com login por e-mail`
