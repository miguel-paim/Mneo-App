# Diário 01-04 · Primeiro deploy no Alwaysdata

- **Data:** 2026-12-13
- **Agente:** Claude (claude-sonnet-5-5), sessão na nuvem a pedido do desenvolvedor
- **Branch:** iteracao/01-04-deploy-alwaysdata
- **Estado final:** Em andamento. O código e o workflow estão prontos; faltam as tarefas do desenvolvedor (seção «Passo a passo») e o primeiro deploy.

## Resumo

Os settings de produção estão completos, a rota `/saude/` confere o banco e responde 503 quando ele cai, e o workflow `.github/workflows/deploy.yml` publica a `main` no Alwaysdata por SSH. Nada disso foi executado contra o servidor real: o agente não tem acesso ao painel, e os últimos critérios (workflow verde, `/saude/` em produção, CSS em produção) só podem ser verificados depois que o desenvolvedor concluir o passo a passo.

## Pesquisa na documentação do Alwaysdata (tarefa 1)

O que a documentação confirma:

- **Site Python:** em **Web > Sites**, tipo **Python WSGI**, com o caminho do arquivo WSGI da aplicação e campos opcionais para diretório de trabalho, variáveis de ambiente, versão do Python e diretório do virtualenv. [Configuring Python](https://help.alwaysdata.com/en/docs/web-hosting/languages/python/configuration/)
- **SSH:** servidor `ssh-[conta].alwaysdata.net`, porta 22, login com o nome da conta; os usuários SSH ficam em **Remote access > SSH/SFTP**, com senha ou chave. Não há acesso root. [SSH](https://help.alwaysdata.com/en/docs/web-hosting/remote-access/ssh/)
- **Chave SSH:** autorizada pelo painel, em **Remote access > SSH/SFTP > SSH keys > Add an SSH key**, e não por `authorized_keys`. A documentação recomenda ED25519 e não aceita DSA. [Using SSH keys](https://help.alwaysdata.com/en/docs/web-hosting/remote-access/ssh/use-keys/)
- **Reiniciar o site:** pelo botão **Restart** ou pela API. [Restart a site](https://help.alwaysdata.com/en/docs/web-hosting/sites/restart-a-site/)
- **API:** base `https://api.alwaysdata.com/v1`, autenticação HTTP basic com o usuário `TOKEN account=CONTA` e senha vazia; o exemplo de reinício é `POST /v1/site/<id>/restart/`. [API](https://help.alwaysdata.com/en/development/api/)
- **Arquivos estáticos:** existe o tipo de site **Static files** (campos nome, endereços, tipo e diretório raiz). [Static files](https://help.alwaysdata.com/en/docs/web-hosting/sites/http-servers/static-files/)
- **Pacotes Python:** a documentação cita `pip` e `virtualenv`. [Python packages](https://help.alwaysdata.com/languages/python/packages)

O que **a documentação não confirma** (e que o passo a passo trata como incerto):

- Se o endereço de um site **Static files** aceita um caminho (`mneo-app.alwaysdata.net/static/`). O desenvolvedor escolheu o mapeamento no painel e não o WhiteNoise; se o endereço com caminho não funcionar, a alternativa é o WhiteNoise, com consulta.
- Se o `uv` instala no servidor e se o Alwaysdata alcança `astral.sh` e `github.com`. Só o desenvolvedor, no SSH, descobre.
- Se o servidor tem o que falta para compilar o `mysqlclient`, que **não** tem pacote pronto para Linux e é compilado na instalação (precisa do compilador e dos cabeçalhos do cliente MariaDB). Se `uv sync` falhar nesse ponto, a alternativa é o PyMySQL, com consulta, já que o RDA-010 prevê o `mysqlclient`.
- Onde ver o número (ID) do site no painel. O passo a passo dá também um comando que lista os sites pela API.

## Arquivos criados ou modificados

| Arquivo | Mudança |
| :------ | :------ |
| `config/settings/prod.py` | `CSRF_TRUSTED_ORIGINS` (padrão: `https://` + cada host aceito) e HSTS configurável por `DJANGO_HSTS_SECONDS`, começando desligado; já tinha HTTPS, cookies seguros e `DJANGO_ALLOWED_HOSTS` obrigatório |
| `apps/nucleo/views.py` | `/saude/` consulta o banco (`SELECT 1`) e responde 503 com `{"status": "indisponivel"}` quando ele falha, sem o texto do erro |
| `apps/nucleo/tests.py` | Teste do 503 com o banco simulado fora (e que a resposta não vaza dados da conexão); teste dos settings de produção |
| `.env.example` | Documenta `DJANGO_CSRF_TRUSTED_ORIGINS` e `DJANGO_HSTS_SECONDS` |
| `.github/workflows/deploy.yml` | Workflow de deploy |

### Como o workflow funciona

A cada push na `main`, o GitHub Actions faz quatro coisas, nesta ordem, e para na primeira que falhar:

1. Grava a chave SSH (do Secret) num arquivo temporário e anota a identidade do servidor.
2. Entra por SSH e, com `set -euo pipefail`, roda `git pull --ff-only`, `uv sync --locked --no-dev`, `migrate` e `collectstatic`. Se o `migrate` falhar, o site **não** é reiniciado e continua com a versão antiga.
3. Reinicia o site pela API do Alwaysdata.
4. Faz `GET https://mneo-app.alwaysdata.net/saude/` com até 6 tentativas; o deploy só fica verde se o site responder 200.

Os segredos entram só como `${{ secrets.* }}`. Há um deploy por vez (`concurrency`), e o job tem 15 minutos de limite.

## Verificação

- `uv run ruff check .` e `ruff format --check .`: sem pendências.
- `test` (MariaDB 10.11.14 da sessão): 24 testes OK, entre eles `test_responde_ok` (200 com o banco no ar) e `test_responde_503_quando_o_banco_esta_fora_sem_expor_o_erro` (503, corpo `{"status": "indisponivel"}`, sem «Access denied» nem o nome do usuário).
- `check --deploy` com `config.settings.prod` e variáveis de exemplo:
  - Com `DJANGO_HSTS_SECONDS=0` (padrão): 1 aviso, `security.W004` (HSTS).
  - Com `DJANGO_HSTS_SECONDS=3600`: o W004 some e aparecem `security.W005` (HSTS para subdomínios) e `security.W021` (preload).
- O arquivo do workflow foi lido como YAML válido, com os quatro passos esperados.
- `grep -n -i "BEGIN\|password\|ssh-ed25519\|token *[:=] *['\"]" .github/workflows/deploy.yml`: nenhum resultado. As únicas credenciais são referências `secrets.*`.

### Avisos do `check --deploy` e justificativas

- **W004 (HSTS desligado):** o HSTS faz o navegador recusar HTTP naquele domínio por todo o prazo informado, e desfazer isso é difícil. Fica desligado no primeiro deploy e sobe em etapas (3600, depois 86400) com `DJANGO_HSTS_SECONDS`, depois que o desenvolvedor confirmar que o HTTPS funciona. O valor definitivo é da Iteração 06-01.
- **W005 e W021:** só aparecem quando o HSTS está ligado. `includeSubDomains` e `preload` não se aplicam a um subdomínio de `alwaysdata.net`, que é um domínio compartilhado, e o preload exige um domínio próprio. Voltam a ser avaliados quando houver domínio próprio (item do backlog).

## Critérios de aceitação

- [x] `check --deploy` sem avisos ou com cada aviso justificado: ver acima.
- [x] Testes da rota `/saude/`: 200 com o banco no ar e 503 com o banco fora.
- [ ] O workflow `deploy` termina com sucesso na aba Actions após o merge na `main` (link da execução: pendente).
- [x] `grep` no workflow não encontra chaves, senhas nem tokens literais.
- [ ] `GET https://mneo-app.alwaysdata.net/saude/` responde 200 em produção (data e hora: pendente).
- [ ] `GET https://mneo-app.alwaysdata.net/` carrega o CSS (200 para `app.css`) e não mostra a tela de erro de debug (pendente).

## Diferenças entre o planejado e o encontrado

- **Mais dois Secrets:** além de `ALWAYSDATA_SSH_HOST`, `ALWAYSDATA_SSH_USER`, `ALWAYSDATA_SSH_KEY` e do token da API, o workflow usa `ALWAYSDATA_ACCOUNT` (o nome da conta, exigido pela autenticação da API) e `ALWAYSDATA_SITE_ID` (o número do site), porque o reinício é pela API.
- **Variáveis de ambiente em dois lugares:** o `migrate` roda pelo SSH, que não enxerga as variáveis cadastradas no site do painel, e o site não lê arquivos `.env`. Por isso o mesmo conjunto de variáveis fica num arquivo `~/mneo.env` no servidor (para o SSH) e nos campos do site no painel (para o site). É uma duplicação consciente: ao mudar uma variável, mude nos dois.
- **Identidade do servidor:** o workflow aceita a identidade que o `ssh-keyscan` encontra na primeira conexão do dia. O risco prático é baixo (a chave privada do deploy não é enviada a ninguém que não tenha a chave de host), mas não é nulo. Se quiser fechar essa brecha, a impressão digital do servidor pode virar um Secret.
- **HSTS:** o plano falava em HSTS pronto no `prod.py`; entregue configurável e desligado, pelo motivo acima.

## Não foi possível verificar

- Tudo o que acontece no servidor e no GitHub: o primeiro `uv sync` lá (e a compilação do `mysqlclient`), o `migrate` em produção, o reinício pela API, o mapeamento de `/static/` e as três últimas medições da lista de critérios.
- A sintaxe exata do cabeçalho de autenticação da API: segui o exemplo da documentação (`APIKEY account=CONTA:`), e o workflow usa o token no lugar de `APIKEY`.

## Passo a passo do desenvolvedor (tarefa 6)

Faça na ordem. Onde o painel do Alwaysdata puder ter nomes um pouco diferentes dos que escrevi, vale o que aparece na tela; me conte o que encontrou. **Nunca** me envie senhas, chaves privadas nem tokens.

### A. Chave de deploy (no seu PC, PowerShell)

```powershell
ssh-keygen -t ed25519 -f $HOME\.ssh\mneo_deploy -N '""' -C "deploy mneo"
```

Isso cria dois arquivos: `mneo_deploy` (privada, **secreta**) e `mneo_deploy.pub` (pública). Sem senha, porque o GitHub Actions precisa usá-la sozinho. Nunca coloque a privada no repositório nem em conversa.

### B. Alwaysdata: acesso SSH

1. **Remote access > SSH/SFTP**: confirme que o usuário da conta (`mneo-app`) tem **shell** habilitada (`/bin/bash`).
2. Na aba **SSH keys**, clique em **Add an SSH key** e cole o conteúdo de `mneo_deploy.pub` (veja com `Get-Content $HOME\.ssh\mneo_deploy.pub`).
3. Teste no PowerShell: `ssh -i $HOME\.ssh\mneo_deploy mneo-app@ssh-mneo-app.alwaysdata.net`. Deve entrar sem pedir senha. Digite `exit` para sair.

### C. Alwaysdata: banco MariaDB

1. No painel, **Databases > MySQL** (o Alwaysdata chama o MariaDB assim): crie um banco e um usuário do banco, e dê ao usuário permissão total nesse banco. Anote o nome do banco, o nome do usuário e a senha (use só letras e números).
2. O servidor do banco é `mysql-mneo-app.alwaysdata.net`, porta 3306. Confira a versão do servidor no painel: deve ser 11.8. Se for outra, me avise antes de seguir.

### D. Servidor: uv, código e variáveis (pelo SSH)

Entre por SSH (passo B3) e rode:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
export PATH="$HOME/.local/bin:$PATH"
uv --version
git clone https://github.com/miguel-paim/Mneo-App.git "$HOME/Mneo-App"
```

Se algum comando for recusado (por exemplo, sem acesso à internet), copie a mensagem de erro e me mande.

Depois crie o arquivo de variáveis, **fora do repositório**:

```bash
nano ~/mneo.env
chmod 600 ~/mneo.env
```

Conteúdo (troque os valores entre `<>`; sem aspas e sem espaços ao redor do `=`):

```
DJANGO_SETTINGS_MODULE=config.settings.prod
DJANGO_SECRET_KEY=<chave nova, gerada com o comando abaixo>
DJANGO_ALLOWED_HOSTS=mneo-app.alwaysdata.net
DJANGO_DB_NAME=<nome do banco>
DJANGO_DB_USER=<usuário do banco>
DJANGO_DB_PASSWORD=<senha do banco>
DJANGO_DB_HOST=mysql-mneo-app.alwaysdata.net
DJANGO_DB_PORT=3306
```

Para gerar a chave (copie o resultado): `python3 -c "import secrets; print(secrets.token_urlsafe(50))"`.

Faça a primeira instalação à mão, para ver erros na hora:

```bash
cd ~/Mneo-App
uv sync --locked --no-dev
uv run --env-file ~/mneo.env python manage.py check
uv run --env-file ~/mneo.env python manage.py migrate --noinput
uv run --env-file ~/mneo.env python manage.py collectstatic --noinput
```

Se o `uv sync` falhar ao compilar o `mysqlclient`, me mande as últimas linhas do erro; é o risco descrito acima.

### E. Alwaysdata: o site

1. **Web > Sites**: edite o site que responde em `mneo-app.alwaysdata.net` (ou crie um com esse endereço).
2. Tipo **Python WSGI**; caminho da aplicação `/home/mneo-app/Mneo-App/config/wsgi.py`; diretório de trabalho `/home/mneo-app/Mneo-App`; diretório do virtualenv `/home/mneo-app/Mneo-App/.venv`; versão do Python 3.12 (em **Environment > Python**, se for preciso).
3. Nas **variáveis de ambiente** do site, cole as mesmas oito linhas do `~/mneo.env`.
4. Crie um segundo site, tipo **Static files**, com o endereço `mneo-app.alwaysdata.net/static/` e o diretório raiz `/home/mneo-app/Mneo-App/staticfiles`. Se o painel não aceitar o caminho no endereço, me avise: a alternativa é o WhiteNoise.
5. Reinicie o site (botão **Restart**) e abra <https://mneo-app.alwaysdata.net/saude/> no navegador: deve aparecer `{"status": "ok"}`.

### F. Token da API e Secrets no GitHub

1. No Alwaysdata, no seu perfil, crie um **token de acesso** (access token) e copie-o.
2. Descubra o número do site: veja o endereço da página do site no painel ou, no PowerShell, rode `curl.exe --user "SEU_TOKEN account=mneo-app:" https://api.alwaysdata.com/v1/site/` (troque `SEU_TOKEN`), que lista os sites com seus `id`.
3. No GitHub: repositório **Settings > Secrets and variables > Actions > New repository secret**. Crie seis Secrets, com estes nomes exatos:

| Secret | Valor |
| :----- | :---- |
| `ALWAYSDATA_SSH_HOST` | `ssh-mneo-app.alwaysdata.net` |
| `ALWAYSDATA_SSH_USER` | `mneo-app` |
| `ALWAYSDATA_SSH_KEY` | o conteúdo **inteiro** do arquivo `mneo_deploy` (a chave privada, com as linhas `BEGIN` e `END`) |
| `ALWAYSDATA_API_TOKEN` | o token do passo F1 |
| `ALWAYSDATA_ACCOUNT` | `mneo-app` |
| `ALWAYSDATA_SITE_ID` | o número do site (passo F2) |

### G. Publicar

Faça o merge do pull request desta iteração. O workflow `deploy` dispara sozinho. Acompanhe na aba **Actions** do GitHub; se algum passo ficar vermelho, abra-o e me mande as últimas linhas.

## Decisões tomadas

- Arquivos estáticos pelo mapeamento no painel, escolha do desenvolvedor, com o WhiteNoise como alternativa se o painel não aceitar.
- Criação da pasta `.github/workflows/` e do `deploy.yml` aprovada pelo desenvolvedor.
- HSTS desligado no primeiro deploy, subindo em etapas depois.

## Pendências e riscos

- Compilação do `mysqlclient` no servidor, `uv` no servidor e o mapeamento de `/static/`: três pontos que a documentação não resolve e que só o primeiro deploy confirma. Cada um tem uma alternativa descrita acima.
- Depois do deploy, falta a tarefa 7: o agente registra aqui o `GET` em `https://mneo-app.alwaysdata.net/saude/` com data e hora, e fecha os três critérios abertos.

## Revisão

A preencher quando os critérios de produção forem verificados.

## Commit sugerido

`Épica 1 - Iteração 01-04: prepara o deploy no Alwaysdata e a rota de saúde com banco`
