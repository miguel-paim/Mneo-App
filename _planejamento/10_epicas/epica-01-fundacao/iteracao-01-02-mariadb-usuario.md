# Iteração 01-02 · MariaDB local e modelo de usuário próprio

- **Épica:** 01 · Fundação
- **Estado:** Em revisão
- **Branch sugerida:** iteracao/01-02-mariadb-usuario
- **Depende de:** 01-01
- **Especificação:** —
- **RDA relacionados:** RDA-002, RDA-006, RDA-010
- **Achados que fecha:** —
- **Mudança de esquema:** sim: primeira migração do projeto, com a tabela de usuários própria. Antes de existir produção, dá para reverter apagando o banco local.

## Objetivo

O projeto se conecta a um MariaDB 11.8 local e tem um modelo de usuário próprio, com o e-mail como identificador, criado antes da primeira migração.

## Escopo e entregas

- Conexão com MariaDB em `base.py` (backend `django.db.backends.mysql`), com os dados lidos do ambiente e o conjunto de caracteres `utf8mb4`.
- App `contas` com o model `Usuario` (e-mail único como login, nome, fuso horário com padrão `America/Sao_Paulo`) e `AUTH_USER_MODEL` apontando para ele.
- Primeira migração do projeto e o usuário registrado no admin do Django.

## Decisões do desenvolvedor

- E-mail e senha como forma de login, sem login social (2026-12-09).
- MariaDB 11.8 em todos os ambientes (2026-12-10).
- `mysqlclient` como driver e branch `iteracao/01-02-mariadb-usuario` aprovados (2026-12-11).

## Plano técnico

- **Driver:** `mysqlclient` (dependência nova, com consulta). Ele exige as bibliotecas de desenvolvimento do MariaDB (ou do MySQL) instaladas no sistema; o diário registra o que foi preciso instalar.
- **Model:** `Usuario` herda de `AbstractBaseUser` e `PermissionsMixin`, com um `UserManager` próprio (`create_user`, `create_superuser`) que normaliza o e-mail. `USERNAME_FIELD = "email"`. O campo de fuso horário guarda um nome IANA e é validado contra `zoneinfo.available_timezones()`.
- **Por que agora:** no Django, trocar o modelo de usuário depois da primeira migração exige reconstruir o banco. Por isso ele vem antes de qualquer outra tabela.
- **Testes:** criação de usuário, normalização do e-mail (maiúsculas no domínio), e-mail duplicado com diferença de maiúsculas e fuso horário inválido.
- **Riscos:** a colação padrão do MariaDB pode tratar e-mails com acentos ou maiúsculas de forma diferente da esperada; o teste de duplicado cobre isso.

## Tarefas

1. Propor `mysqlclient` como dependência (peso, alternativa e por quê) e adicioná-lo com aprovação.
2. Configurar `DATABASES` em `base.py` lendo host, porta, nome, usuário e senha do ambiente, com `charset` `utf8mb4`, e atualizar o `.env.example`. Depende da 1.
3. Criar a app `contas` com o model `Usuario` e o seu manager. Depende da 2.
4. Definir `AUTH_USER_MODEL = "contas.Usuario"` e registrar o model no admin. Depende da 3.
5. Criar a primeira migração com `makemigrations` e pedir aprovação para aplicar com `migrate` no banco local. Depende da 4.
6. Escrever os testes do model e do manager. Depende da 3.
7. Rodar `check` e `test` contra o MariaDB local e registrar no diário a versão exata usada (`SELECT VERSION();`), que deve ser 11.8.x.

## Critérios de aceitação

- [x] `uv run python manage.py check` termina sem erros com o MariaDB local configurado.
- [x] `uv run python manage.py showmigrations` mostra a migração inicial de `contas` aplicada no banco local.
- [x] `uv run python manage.py test apps.contas` passa, incluindo os testes de e-mail duplicado e de fuso horário inválido.
- [x] `uv run python manage.py createsuperuser` pede e-mail, não nome de usuário (verificado manualmente e registrado no diário).
- [x] `settings.AUTH_USER_MODEL` vale `"contas.Usuario"`.

## Tarefas do desenvolvedor

1. Instalar o MariaDB 11.8 localmente (a mesma versão do Alwaysdata) e criar um banco e um usuário para o projeto.
2. Preencher o `.env` local com os dados de conexão.

## Fora do escopo

- Telas de cadastro e login (Épica 02).

## Dados necessários

### Do negócio

- Nenhum.

### Do desenvolvedor

- Nenhum.
