# Iteração 01-01 · Projeto Django com uv e settings por ambiente

- **Épica:** 01 · Fundação
- **Estado:** Em revisão
- **Branch sugerida:** iteracao/01-01-projeto-django
- **Depende de:** —
- **Especificação:** —
- **RDA relacionados:** RDA-002, RDA-009, RDA-013
- **Achados que fecha:** —

## Objetivo

O repositório tem um projeto Django 5.2 que instala com `uv sync`, roda localmente e lê a configuração de variáveis de ambiente, com settings separados para desenvolvimento e produção.

## Escopo e entregas

- `pyproject.toml` e `uv.lock` com Python 3.12 e Django 5.2 LTS.
- Projeto em `config/` com `config/settings/base.py`, `dev.py` e `prod.py`.
- Pasta `apps/` com a app `nucleo`, que tem a rota `/saude/` respondendo `{"status": "ok"}`.
- `.env.example` com todas as variáveis que o projeto lê, sem valores secretos.
- `.gitignore` para Python, Django, `.env` e o executável do Tailwind.
- `LICENSE` na raiz com a licença proprietária (RDA-013).

## Decisões do desenvolvedor

- Python 3.12 com uv e Django 5.2 LTS (2026-12-09).
- Licença proprietária, todos os direitos reservados a Miguel Paim (2026-12-10).

## Plano técnico

- **Settings:** `base.py` reúne o que vale para todos os ambientes; `dev.py` e `prod.py` importam dele e mudam só o necessário (`DEBUG`, `ALLOWED_HOSTS`, segurança). A variável `DJANGO_SETTINGS_MODULE` escolhe o arquivo. A leitura das variáveis de ambiente usa `os.environ`, sem dependência nova: se uma variável obrigatória faltar, o app falha ao iniciar com uma mensagem clara (padrão "falhar cedo").
- **Banco:** nesta iteração ainda não há banco configurado (o MariaDB entra na 01-02, e o SQLite não é usado em nenhum ambiente). O teste da rota de saúde usa `SimpleTestCase`, que não precisa de banco.
- **App `nucleo`:** guarda o que não pertence a nenhum módulo do negócio (rota de saúde, páginas institucionais). A view de saúde não consulta o banco nesta iteração.
- **Padrões que se aplicam:** responsabilidade única (seção 10 do `AGENTS.md`), nenhum segredo no código, `DEBUG = False` em `prod.py`.
- **Riscos:** criar o projeto com o `startproject` padrão deixa um `settings.py` único; ele precisa ser convertido em pacote antes de qualquer outra coisa.

## Tarefas

1. Inicializar o projeto com `uv init` e adicionar `django` (versão 5.2) com consulta prévia, conforme `AGENTS.md`.
2. Criar o projeto Django em `config/` e converter `settings.py` no pacote `config/settings/` (`base.py`, `dev.py`, `prod.py`). Depende da 1.
3. Ler `SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS` e as variáveis do banco de `os.environ`, com erro claro quando uma obrigatória faltar. Depende da 2.
4. Criar `.env.example`, `.gitignore` e `LICENSE`. O `LICENSE` diz: `Copyright (c) 2026 Miguel Paim. Todos os direitos reservados.`, seguido da proibição de copiar, modificar, distribuir ou usar o código sem autorização por escrito.
5. Criar a pasta `apps/` e a app `nucleo`, com a view e a rota `/saude/` e o teste dela. Depende da 2.
6. Propor `ruff` como dependência de desenvolvimento (peso, alternativa e por quê) e, se aprovado, configurá-lo no `pyproject.toml`.
7. Rodar `check` e `test` e registrar os resultados no diário, explicando em poucas linhas o papel de cada arquivo criado.

## Critérios de aceitação

- [x] `uv sync` instala as dependências a partir do `uv.lock` sem erros.
- [x] `uv run python manage.py check` termina sem erros com `DJANGO_SETTINGS_MODULE=config.settings.dev`.
- [x] `GET /saude/` responde 200 com `{"status": "ok"}`, verificado por um teste automatizado.
- [x] Sem `SECRET_KEY` no ambiente, o app não inicia e mostra uma mensagem que diz qual variável falta.
- [x] `grep` por `SECRET_KEY =` com um valor literal no código não encontra nada fora de `.env.example`.
- [x] `config/settings/prod.py` define `DEBUG = False`.
- [x] `LICENSE` existe na raiz com o aviso de copyright de Miguel Paim.

## Fora do escopo

- Conexão com MariaDB e modelo de usuário (01-02).
- Templates e CSS (01-03).

## Dados necessários

### Do negócio

- Nenhum.

### Do desenvolvedor

- Aprovação das dependências `django` e, opcionalmente, `ruff`.
