# Iteração 01-04 · Primeiro deploy no Alwaysdata

- **Épica:** 01 · Fundação
- **Estado:** Em andamento
- **Branch sugerida:** iteracao/01-04-deploy-alwaysdata
- **Depende de:** 01-02, 01-03
- **Especificação:** —
- **RDA relacionados:** RDA-004, RDA-011
- **Achados que fecha:** —
- **Mudança de esquema:** sim: primeira aplicação das migrações no banco de produção, que nasce vazio.
- **Backup antes do deploy:** não se aplica (o banco de produção ainda não tem dados).

## Objetivo

A versão da branch `main` roda no Alwaysdata com os settings de produção, e a rota `/saude/` responde 200 em `mneo-app.alwaysdata.net`.

## Escopo e entregas

- `config/settings/prod.py` pronto para o Alwaysdata: `ALLOWED_HOSTS`, `CSRF_TRUSTED_ORIGINS`, HTTPS, cookies seguros, HSTS e `STATIC_ROOT`.
- Rota `/saude/` verificando também a conexão com o banco.
- Workflow `.github/workflows/deploy.yml`: a cada push na `main`, entra por SSH no Alwaysdata e roda `git pull`, `uv sync`, `migrate`, `collectstatic` e o restart do site.
- Um passo a passo da configuração inicial no diário (chave SSH, Secrets do GitHub, variáveis de ambiente, site estático), confirmado na documentação oficial do Alwaysdata.

## Plano técnico

- **Pesquisa primeiro:** antes de escrever configuração, o agente lê a documentação do Alwaysdata (Python/WSGI, acesso SSH, instalação do `uv` no servidor, restart do site pela API, arquivos estáticos) e registra no diário o que encontrou, com os links. Nada é suposto.
- **Workflow:** o job só roda em push na `main`. Usa os Secrets `ALWAYSDATA_SSH_HOST`, `ALWAYSDATA_SSH_USER`, `ALWAYSDATA_SSH_KEY` e, para o restart, um token da API do Alwaysdata. Os comandos no servidor rodam com `set -e`, para que um `migrate` com erro interrompa o deploy antes do restart. Nenhum segredo aparece no arquivo do workflow nem nos logs.
- **CSS:** `static/css/app.css` chega pelo repositório (compilado e minificado pelo desenvolvedor antes do commit); o servidor não compila nada.
- **Estáticos:** a forma de servir `static/` (pelo próprio Alwaysdata ou por um middleware) é decidida com base nessa pesquisa. Se exigir uma dependência nova, ela é proposta com consulta.
- **Segurança:** `check --deploy` com os settings de produção orienta as configurações. Cada aviso que permanecer é justificado no diário.
- **Saúde:** `/saude/` faz uma consulta mínima ao banco e responde 503 se ele estiver fora, sem expor detalhes do erro.
- **Riscos:** o agente não tem acesso ao painel. A verificação final em produção é feita pelo agente com uma requisição HTTP.

## Tarefas

1. Pesquisar a documentação oficial do Alwaysdata (SSH, `uv` no servidor, restart pela API, site de arquivos estáticos) e registrar as conclusões e os links no diário.
2. Completar `prod.py` com hosts, HTTPS, cookies seguros, HSTS e `STATIC_ROOT`, lendo os valores do ambiente, e atualizar o `.env.example`. Depende da 1.
3. Fazer a rota `/saude/` verificar o banco e responder 503 quando ele estiver fora, com testes para os dois casos.
4. Rodar `check --deploy` com os settings de produção e corrigir ou justificar cada aviso. Depende da 2.
5. Criar `.github/workflows/deploy.yml` com os passos do plano técnico (criar a pasta `.github/` exige consulta). Depende da 1.
6. Escrever no diário o passo a passo da configuração inicial para o desenvolvedor executar, com os Secrets e as variáveis de ambiente necessários. Depende de 1, 2 e 5.
7. Depois que o desenvolvedor publicar, fazer `GET` em `https://mneo-app.alwaysdata.net/saude/` e registrar o resultado no diário.

## Tarefas do desenvolvedor

1. Criar no Alwaysdata o site Python, o banco MariaDB 11.8 (seção «Databases > MySQL» do painel) e o usuário do banco.
2. Configurar as variáveis de ambiente de produção (incluindo uma `SECRET_KEY` nova).
3. Gerar a chave SSH de deploy, autorizá-la no Alwaysdata e cadastrar os Secrets no GitHub, conforme o passo a passo do diário.
4. Fazer o primeiro clone no servidor e o merge na `main` que dispara o workflow.

## Critérios de aceitação

- [x] `uv run python manage.py check --deploy --settings=config.settings.prod` (com variáveis de exemplo) não mostra avisos, ou cada aviso está justificado no diário.
- [x] Testes da rota `/saude/` passam: 200 com o banco disponível e 503 com o banco indisponível.
- [ ] O workflow `deploy` termina com sucesso na aba Actions do GitHub após o merge na `main` (link da execução no diário).
- [x] `grep` no workflow não encontra chaves, senhas nem tokens literais, só referências a `secrets.*`.
- [ ] `GET https://mneo-app.alwaysdata.net/saude/` responde 200 em produção, registrado no diário com data e hora.
- [ ] `GET https://mneo-app.alwaysdata.net/` em produção carrega o CSS (resposta 200 para `app.css`) e a página não mostra a tela de erro de debug do Django.

## Deploy

- **Passos:** configuração inicial do diário, feita uma vez pelo desenvolvedor; depois, cada merge na `main` publica pelo workflow.
- **Verificação depois de publicar:** os dois últimos critérios.
- **Como reverter:** reverter o commit na `main` (o workflow publica a versão anterior). Como o banco começa vazio, não há dados a recuperar.

## Fora do escopo

- Tarefa agendada dos avisos (Épica 05).
- Domínio próprio (item do backlog).

## Dados necessários

### Do negócio

- Nenhum.

### Do desenvolvedor

- Nenhum. Deploy e CSS decididos no RDA-011.
