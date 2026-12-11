# Épica 01 · Fundação

- **Estado:** Pendente
- **Objetivo:** deixar o projeto Django pronto para receber funcionalidades: rodando localmente com MariaDB, com o CSS compilado, a tradução preparada e uma primeira versão respondendo em produção no Alwaysdata.

## Escopo

1. Projeto Django 5.2 com uv, settings por ambiente e variáveis de ambiente.
2. Conexão com MariaDB 11.8 e modelo de usuário próprio, antes da primeira migração.
3. Template base, compilação do Tailwind CSS v4 com o CLI standalone e sistema de tradução ativo.
4. Primeiro deploy no Alwaysdata com uma rota de verificação de saúde.

## Fora do escopo

- Telas de cadastro e login (Épica 02).
- Tokens visuais do `DESIGN.md` além do mínimo para o template base (Épica 02).
- Tarefa agendada dos avisos (Épica 05).

## Iterações

| Iteração | Nome |
| :------- | :--- |
| 01-01 | Projeto Django com uv e settings por ambiente |
| 01-02 | MariaDB local e modelo de usuário próprio |
| 01-03 | Template base, Tailwind v4 e tradução |
| 01-04 | Primeiro deploy no Alwaysdata |

## Decisões da épica

- Stack, banco, hospedagem, tradução e branches conforme RDA-002, RDA-010, RDA-003, RDA-004, RDA-008 e RDA-009.
- Django é novo para o desenvolvedor: cada diário explica em poucas linhas por que cada peça existe (settings por ambiente, modelo de usuário próprio, migrações).

## Regras comuns da épica

- Nenhuma dependência além de `django`, `mysqlclient` e, se aprovada, `ruff` como dependência de desenvolvimento. Qualquer outra exige consulta.

## Critério de conclusão

- `uv run python manage.py check --deploy` com os settings de produção não mostra avisos de segurança, ou cada aviso restante está justificado no diário.
- A rota de saúde responde 200 em produção, em `https://mneo-app.alwaysdata.net/saude/`.
- `uv run python manage.py test` passa localmente com MariaDB 11.8.
- A auditoria da épica foi feita e os achados Altos estão resolvidos.

## Fechamento

Ao fechar a épica, escreva `diarios/diario-01-fechamento.md`, com a revisão no fechamento. Aqui só fica o link.

- **Diário de fechamento:** —
