# Diário 01-01 · Projeto Django com uv e settings por ambiente

- **Data:** 2026-12-11
- **Agente:** Claude (claude-sonnet-5-5), sessão na nuvem a pedido do desenvolvedor
- **Branch:** iteracao/01-01-projeto-django
- **Estado final:** Em revisão

## Resumo

O repositório agora tem um projeto Django 5.2 LTS que instala com `uv sync` em Python 3.12, com settings separados para desenvolvimento e produção, lidos de variáveis de ambiente, e a rota `/saude/` respondendo `{"status": "ok"}`. Entraram também o `.env.example`, o `.gitignore`, a licença proprietária e o ruff configurado. Ainda não há banco: ele entra na 01-02.

## Arquivos criados ou modificados

| Arquivo | Mudança |
| :------ | :------ |
| `pyproject.toml`, `uv.lock`, `.python-version` | Projeto `mneo` em Python 3.12 (`==3.12.*`), Django `>=5.2,<5.3` (instalado 5.2.20) e ruff 0.17.7 como dependência de desenvolvimento, com a configuração dele |
| `manage.py` | Entrada dos comandos; usa `config.settings.dev` se `DJANGO_SETTINGS_MODULE` não for definido |
| `config/settings/ambiente.py` | Funções `exigir`, `ler_booleano` e `ler_lista`, que leem variáveis de ambiente e param o app com uma mensagem clara quando falta uma |
| `config/settings/base.py` | O que vale para todos os ambientes: apps, middleware, pt-br, `America/Sao_Paulo`, `USE_TZ = True`, `SECRET_KEY` obrigatória |
| `config/settings/dev.py` | `DEBUG` ligado por padrão e hosts locais |
| `config/settings/prod.py` | `DEBUG = False`, `DJANGO_ALLOWED_HOSTS` obrigatória, HTTPS atrás do proxy do Alwaysdata e cookies seguros |
| `config/urls.py`, `config/wsgi.py` | Rotas principais e entrada WSGI (usa os settings de produção por padrão) |
| `apps/nucleo/` | App `nucleo` com a view e a rota `/saude/` e os testes |
| `.env.example`, `.gitignore`, `LICENSE` | Variáveis sem valores secretos, arquivos que o Git ignora e licença proprietária (RDA-013) |
| `_planejamento/00_produto/propostas-documentos-protegidos.md` | Criado com a proposta P-001 |

### Para que serve cada peça (Django é novo para o desenvolvedor)

- **`manage.py`:** é por ele que se rodam os comandos do Django (`runserver`, `test`, `migrate`).
- **Settings por ambiente:** o computador local e o servidor precisam de configurações diferentes (no servidor, `DEBUG` desligado e HTTPS obrigatório). Em vez de um `settings.py` cheio de `if`, `base.py` guarda o comum e `dev.py` e `prod.py` mudam só o que difere. A variável `DJANGO_SETTINGS_MODULE` escolhe qual usar.
- **Variáveis de ambiente:** a chave secreta e as senhas nunca ficam no código. Elas ficam no `.env` (local, fora do Git) ou no painel do servidor. Se faltar uma obrigatória, o app nem inicia, o que é melhor do que subir quebrado ("falhar cedo").
- **`apps/nucleo`:** cada área do negócio é uma "app" do Django. A `nucleo` guarda o que não é de nenhuma área, como a rota de saúde, que o deploy e o monitoramento usam para saber se o site está no ar.
- **`uv.lock`:** fixa a versão exata de cada pacote, para o seu PC, o servidor e o GitHub Actions instalarem exatamente as mesmas versões.

## Verificação

- `uv sync` (com `.venv` apagada antes): instalou Django 5.2.20, asgiref, sqlparse e ruff sem erros; `uv run python --version` mostrou Python 3.12.3.
- `DJANGO_SETTINGS_MODULE=config.settings.dev uv run python manage.py check`: "System check identified no issues (0 silenced)."
- `uv run python manage.py test -v 2`: 5 testes, todos OK, sem criar banco ("Skipping setup of unused database(s)").
- `uv run python manage.py check` sem `DJANGO_SECRET_KEY`: parou com `ImproperlyConfigured: A variável de ambiente DJANGO_SECRET_KEY é obrigatória e não foi definida. Veja o arquivo .env.example.`
- `runserver` local com um arquivo de ambiente temporário e `curl -i http://127.0.0.1:8123/saude/`: `HTTP/1.1 200 OK` e `{"status": "ok"}`. Servidor encerrado em seguida.
- `check --deploy` com `config.settings.prod`: um aviso, `security.W004` (HSTS). Ver «Pendências e riscos».
- `grep -rn "SECRET_KEY = ['\"]" --include=*.py` (fora da `.venv`): nenhum resultado.
- `uv run ruff check .` e `uv run ruff format --check .`: sem problemas, depois de uma formatação em `apps/nucleo/tests.py`.

## Critérios de aceitação

- [x] `uv sync` instala as dependências a partir do `uv.lock` sem erros (verificado com a `.venv` apagada antes).
- [x] `check` termina sem erros com `config.settings.dev` ("no issues").
- [x] `GET /saude/` responde 200 com `{"status": "ok"}`, verificado por `SaudeTests.test_responde_ok` e pelo `curl` no servidor local.
- [x] Sem `SECRET_KEY` o app não inicia e diz qual variável falta (`test_sem_secret_key_nao_inicia_e_diz_qual_variavel_falta` e a execução manual acima).
- [x] Nenhuma `SECRET_KEY` literal no código (grep vazio; o `.env.example` tem o campo em branco).
- [x] `config/settings/prod.py` define `DEBUG = False` (linha 6), e `test_producao_desliga_debug` confirma `False` mesmo com `DJANGO_DEBUG=true`.
- [x] `LICENSE` na raiz com o aviso de copyright de Miguel Paim.

## Diferenças entre o planejado e o encontrado

- **Nomes das variáveis:** usam o prefixo `DJANGO_` (`DJANGO_SECRET_KEY`, `DJANGO_DEBUG`, `DJANGO_ALLOWED_HOSTS`) para não colidir com variáveis de outros programas no servidor.
- **Variáveis do banco:** a tarefa 3 pedia lê-las já, mas o plano técnico diz que nesta iteração não há banco. Lê-las agora as tornaria obrigatórias antes de existirem. Elas entram junto com a conexão, na 01-02.
- **Carregar o `.env`:** sem dependência nova, o caminho é `uv run --env-file .env ...`. Os comandos do `AGENTS.md` não trazem essa opção; registrei a proposta P-001 em `propostas-documentos-protegidos.md`.
- **Python fixado em `==3.12.*`:** o `uv init` aceitou qualquer versão a partir da 3.12 e criou o ambiente com 3.13. A restrição e o `.python-version` garantem 3.12 em todo lugar, igual ao servidor.

## Revisão manual do desenvolvedor

No seu PC, na pasta `Mneo-App`:

1. `git fetch` e `git switch iteracao/01-01-projeto-django`.
2. `uv sync`.
3. `copy .env.example .env` e preencha `DJANGO_SECRET_KEY` com o valor que o comando indicado no próprio arquivo gera.
4. `uv run --env-file .env python manage.py test` deve mostrar 5 testes OK.
5. `uv run --env-file .env python manage.py runserver` e abra <http://127.0.0.1:8000/saude/>: deve aparecer `{"status": "ok"}`.

## Decisões tomadas

- ruff aprovado pelo desenvolvedor como dependência de desenvolvimento, com regras E, F, W, I, B, UP e DJ e linhas de até 100 caracteres.
- A rota `/saude/` aceita só `GET` (outro método responde 405).
- Em produção, `DJANGO_ALLOWED_HOSTS` também é obrigatória, testada por `test_producao_sem_allowed_hosts_nao_inicia`.

## Pendências e riscos

- `check --deploy` avisa `security.W004` porque `SECURE_HSTS_SECONDS` não está definido. O HSTS é praticamente irreversível no navegador e depende do HTTPS do domínio funcionando, então fica para a Iteração 06-01 (segurança de produção), depois do primeiro deploy. Esta justificativa atende ao critério de conclusão da Épica 01.

## Revisão

- **Resultado frente ao objetivo:** cumprido. O projeto instala, roda localmente e lê a configuração de variáveis de ambiente, com settings por ambiente.
- **O que aprendemos:** o `uv init` não respeita sozinho a versão do Python pedida no `requires-python` mínimo; fixar a versão evita diferenças entre ambientes.
- **O que muda para o que vem a seguir:** a 01-02 lê as variáveis do banco (`DJANGO_DB_*`) e as acrescenta ao `.env.example`; se a P-001 for aplicada, os comandos já incluem `--env-file .env`.

## Commit sugerido

`Épica 1 - Iteração 01-01: cria o projeto Django com uv, settings por ambiente e rota de saúde`
