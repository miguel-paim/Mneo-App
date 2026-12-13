# Propostas de mudança em documentos protegidos

Mudanças que os agentes propõem para `AGENTS.md`, `DESIGN.md`, `README.md`, `_planejamento/README.md`, `_planejamento/modelos/` ou `.claude/`. **Nenhum agente as aplica:** quem revisa e aplica é o desenvolvedor. É a única fonte vigente de propostas: elas não se repetem nos diários, que só apontam para cá.

## Como aplicá-las

1. Revise a tabela de estado e abra cada proposta `Pendente`.
2. Confira se o «Texto atual» continua igual no documento. Se mudou, a proposta não vale mais: peça ao agente que a refaça.
3. Aplique o «Texto proposto» ou descarte a proposta, e mude o estado dela na tabela com a data.

## Estado das propostas

| ID | Documento e seção | Origem | Data | Estado |
| :- | :---------------- | :----- | :--- | :----- |
| P-001 | `AGENTS.md` · 6. Comandos | Iteração 01-01 | 2026-12-11 | Pendente |
| P-002 | `AGENTS.md` · 6. Comandos | Iteração 01-03 | 2026-12-13 | Pendente |

## P-001 · Carregar o `.env` nos comandos de desenvolvimento

- **Documento:** `AGENTS.md`
- **Seção:** 6. Comandos
- **Por quê:** os settings leem a configuração só de variáveis de ambiente, sem dependência como `python-dotenv`. O uv carrega o arquivo `.env` com a opção `--env-file`, que funciona igual no Windows e no Linux. Sem essa opção nos comandos, `runserver` e `test` param com o erro de `DJANGO_SECRET_KEY` ausente, e cada pessoa ou agente precisa descobrir como definir as variáveis por conta própria.

**Texto atual** (copiado literalmente do documento):

```text
uv sync                                         # instala as dependências do uv.lock
uv run python manage.py runserver               # servidor local
uv run python manage.py check                   # verificação do Django (obrigatória)
uv run python manage.py test                    # testes (obrigatórios os pertinentes)
```

**Texto proposto:**

```text
uv sync                                         # instala as dependências do uv.lock
cp .env.example .env                            # uma vez: crie o .env e preencha DJANGO_SECRET_KEY
uv run --env-file .env python manage.py runserver   # servidor local
uv run --env-file .env python manage.py check       # verificação do Django (obrigatória)
uv run --env-file .env python manage.py test        # testes (obrigatórios os pertinentes)
```

E acrescentar, logo depois do bloco: «Os demais comandos `manage.py` também levam `--env-file .env`. O agente nunca lê o `.env`: o uv o carrega sem que o conteúdo passe pela conversa.»

## P-002 · Gerar o catálogo de traduções sem os caminhos dos arquivos

- **Documento:** `AGENTS.md`
- **Seção:** 6. Comandos
- **Por quê:** o `makemessages` escreve em cada texto o caminho do arquivo e a linha (`#: apps/contas/admin.py:15`). No Windows os caminhos saem com barra invertida (`.\apps\contas\admin.py`), então rodar o comando em dois sistemas gera diferenças enormes sem mudança de texto. Com `--no-location` e `--no-obsolete`, o `.po` fica igual em qualquer sistema e só muda quando um texto muda. Verificado: duas execuções seguidas dão arquivos idênticos.

**Texto atual:** o `AGENTS.md` não traz nenhum comando de tradução.

**Texto proposto**, para acrescentar ao bloco de comandos:

```text
uv run --env-file .env python manage.py makemessages -l pt_BR --no-location --no-obsolete   # atualiza o catálogo (um idioma por vez)
```
