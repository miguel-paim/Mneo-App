# .claude · Permissões e proteções do Claude Code

Esta pasta define o que o Claude Code pode fazer no repositório sem perguntar, o que deve consultar antes, o que é proibido e o que os hooks bloqueiam. Este README explica cada grupo de regras e por que ele existe. Nenhum agente edita esta pasta: quem a mantém é o desenvolvedor.

---

## 1. O que há nesta pasta

| Arquivo | Para que serve |
| :------ | :------------- |
| `settings.json` | Permissões (`allow`, `ask`, `deny`) e registro dos hooks. |
| `README.md` | Esta explicação. |
| `commands/` | Atalhos do Claude Code (seção 7). Remetem aos fluxos de `_planejamento/README.md`, que todos os agentes seguem. |
| `hooks/proteger-segredos.sh` | Bloqueia a leitura, a busca e a edição de arquivos com segredos. |
| `hooks/restringir-documentos.sh` | Bloqueia a criação de arquivos `.md` que não estão na lista de documentos permitidos. |
| `hooks/documentos-permitidos.md` | Lista fechada de documentos: usada pelo hook, pelo `settings.json` e pelo `AGENTS.md`. |

## 2. Como as regras são resolvidas

- O Claude Code avalia primeiro `deny`, depois `ask` e por último `allow`. A primeira lista que bate decide, não importa qual regra é mais específica: uma regra de `allow` nunca abre uma exceção dentro de uma de `ask` ou `deny`.
- O que não bate com nenhuma regra fica com o comportamento do modo de permissões ativo (no modo padrão, o Claude Code pergunta).
- Os caminhos que começam com `/` são lidos a partir da raiz do projeto; `*` cobre um nível de pasta e `**` qualquer profundidade. `Bash(comando *)` bate com o comando e qualquer argumento.
- Os hooks são executados **antes** das permissões e o bloqueio deles vale até nos modos que aprovam tudo.
- `settings.local.json`, se existir, é pessoal: não é versionado e não deve ser usado para afrouxar as regras de `deny`.
- Se na pasta do projeto ou acima dela existir um `CLAUDE.md` ou um `CLAUDE.local.md`, o Claude Code lê esse arquivo e deixa de carregar o `AGENTS.md`. Quem precisar de instruções pessoais deve começar o seu `CLAUDE.local.md` com a linha `@AGENTS.md`.

## 3. `allow` · Sem consulta

| Grupo | Regras | Por quê |
| :---- | :----- | :------ |
| Comandos do projeto (Django) | `Bash(python manage.py runserver)`, `Bash(python manage.py runserver *)`, `Bash(uv run python manage.py runserver)`, `Bash(uv run python manage.py runserver *)`, `Bash(python manage.py check)`, `Bash(python manage.py check *)`, `Bash(uv run python manage.py check)`, `Bash(uv run python manage.py check *)`, `Bash(python manage.py test)`, `Bash(python manage.py test *)`, `Bash(uv run python manage.py test)`, `Bash(uv run python manage.py test *)`, `Bash(python manage.py makemigrations)`, `Bash(python manage.py makemigrations *)`, `Bash(uv run python manage.py makemigrations)`, `Bash(uv run python manage.py makemigrations *)`, `Bash(python manage.py showmigrations)`, `Bash(python manage.py showmigrations *)`, `Bash(uv run python manage.py showmigrations)`, `Bash(uv run python manage.py showmigrations *)`, `Bash(python manage.py sqlmigrate)`, `Bash(python manage.py sqlmigrate *)`, `Bash(uv run python manage.py sqlmigrate)`, `Bash(uv run python manage.py sqlmigrate *)`, `Bash(uv sync)`, `Bash(uv run pytest)`, `Bash(uv run pytest *)`, `Bash(pytest)`, `Bash(pytest *)`, `Bash(python -m pytest *)`, `Bash(uv run ruff check *)`, `Bash(uv run ruff format *)`, `Bash(ruff check *)`, `Bash(ruff format *)`, `Bash(python --version)`, `Bash(uv --version)`, `Bash(pip list)`, `Bash(pip freeze)` | Servidor local, verificações, testes, formatação e criação ou inspeção de migrações: não mexem em dados. |
| Git | `Bash(git status)`, `Bash(git status *)`, `Bash(git diff)`, `Bash(git diff *)`, `Bash(git log *)`, `Bash(git show *)`, `Bash(git blame *)` | Ler o estado e o histórico é necessário para entender o código e não muda nada. |
| Sistema e serviços | `Bash(ls *)` | Listar pastas não modifica o repositório. |
| Edição (Django) | `Edit(/**/*.py)`, `Edit(/**/templates/**)`, `Edit(/**/static/**)`, `Edit(/tests/**)` | Código Python, templates, estáticos e testes são as pastas de trabalho. |
| Edição (documentos de planejamento) | `Edit(/_planejamento/00_produto/produto.md)`, `Edit(/_planejamento/00_produto/registro-pendencias.md)`, `Edit(/_planejamento/00_produto/registro-arquivo.md)`, `Edit(/_planejamento/00_produto/decisoes.md)`, `Edit(/_planejamento/00_produto/propostas-documentos-protegidos.md)`, `Edit(/_planejamento/00_produto/auditoria-tecnica.md)`, `Edit(/_planejamento/00_produto/auditorias/auditoria-*.md)`, `Edit(/_planejamento/10_epicas/epica-*/definicao-epica-*.md)`, `Edit(/_planejamento/10_epicas/epica-*/iteracao-*.md)`, `Edit(/_planejamento/10_epicas/epica-*/diarios/diario-*.md)`, `Edit(/_planejamento/20_especificacoes/spec-*.md)` | Só os documentos vivos de `hooks/documentos-permitidos.md`. Um arquivo com outro nome não é criado em silêncio: o Claude Code pergunta, e além disso o hook `restringir-documentos.sh` o bloqueia. |
| Web (Django) | `WebFetch(domain:docs.djangoproject.com)`, `WebFetch(domain:docs.python.org)` | Documentação oficial do Django e do Python. |

## 4. `ask` · Requer consulta

| Grupo | Regras | Por quê |
| :---- | :----- | :------ |
| Comandos do projeto (Django) | `Bash(uv add *)`, `Bash(uv remove *)`, `Bash(uv lock *)`, `Bash(pip install *)`, `Bash(pip uninstall *)`, `Bash(python -m pip install *)`, `Bash(python manage.py migrate)`, `Bash(python manage.py migrate *)`, `Bash(uv run python manage.py migrate)`, `Bash(uv run python manage.py migrate *)`, `Bash(python manage.py createsuperuser)`, `Bash(python manage.py createsuperuser *)`, `Bash(uv run python manage.py createsuperuser)`, `Bash(uv run python manage.py createsuperuser *)`, `Bash(python manage.py collectstatic)`, `Bash(python manage.py collectstatic *)`, `Bash(uv run python manage.py collectstatic)`, `Bash(uv run python manage.py collectstatic *)` | Instalar dependências, aplicar migrações, criar superusuários ou coletar estáticos muda o ambiente ou o banco de dados: depende de para qual banco aponta. |
| Git | `Bash(git branch)`, `Bash(git branch *)`, `Bash(git checkout *)`, `Bash(git switch *)`, `Bash(git stash *)`, `Bash(git add *)`, `Bash(git restore *)`, `Bash(git fetch *)` | Criar ou trocar de branch, preparar mudanças ou descartá-las é aprovado pelo desenvolvedor: as branches seguem a convenção do projeto e `checkout` ou `restore` podem perder trabalho não salvo. |
| Sistema e serviços | `Bash(rm *)`, `Bash(mv *)` | Mover ou apagar arquivos exige aprovação porque pode quebrar referências ou perder trabalho. |
| Edição | `Edit(/.gitignore)`, `Edit(/.gitattributes)`, `Edit(/.env.example)` | `.gitignore`, `.gitattributes` e `.env.example` são versionados e afetam todo o time. `.env.example` não tem segredos reais, por isso pode ser lido e editado com consulta. |
| Edição (Django) | `Edit(/**/settings.py)`, `Edit(/**/settings/**)`, `Edit(/**/migrations/**)`, `Edit(/pyproject.toml)`, `Edit(/requirements*.txt)`, `Edit(/manage.py)` | Configuração, migrações e arquivos de dependências: uma migração aplicada nunca é editada e um erro na configuração quebra a inicialização. |

## 5. `deny` · Proibido

| Grupo | Regras | Por quê |
| :---- | :----- | :------ |
| Comandos do projeto (Django) | `Bash(pip download *)`, `Bash(twine *)`, `Bash(uv publish *)`, `Bash(psql *)`, `Bash(mysql *)`, `Bash(mariadb *)`, `Bash(mongosh *)`, `Bash(python manage.py flush)`, `Bash(python manage.py flush *)`, `Bash(uv run python manage.py flush)`, `Bash(uv run python manage.py flush *)`, `Bash(python manage.py dbshell)`, `Bash(python manage.py dbshell *)`, `Bash(uv run python manage.py dbshell)`, `Bash(uv run python manage.py dbshell *)`, `Bash(python manage.py sqlflush)`, `Bash(python manage.py sqlflush *)`, `Bash(uv run python manage.py sqlflush)`, `Bash(uv run python manage.py sqlflush *)` | Esvaziar o banco (`flush`, `sqlflush`), abrir o console dele ou publicar pacotes não tem caso de uso legítimo para um agente. |
| Git | `Bash(git commit)`, `Bash(git commit *)`, `Bash(git push)`, `Bash(git push *)`, `Bash(git merge)`, `Bash(git merge *)`, `Bash(git pull)`, `Bash(git pull *)`, `Bash(git rebase *)`, `Bash(git cherry-pick *)`, `Bash(git revert *)`, `Bash(git reset *)`, `Bash(git tag *)`, `Bash(git clean *)`, `Bash(git remote *)`, `Bash(git config *)`, `Bash(git apply *)`, `Bash(git update-index *)`, `Bash(git filter-branch *)`, `Bash(git filter-repo *)`, `Bash(git branch -d *)`, `Bash(git branch -D *)`, `Bash(git branch --delete *)`, `Bash(git -C *)`, `Bash(gh pr merge *)`, `Bash(gh repo *)`, `Bash(gh release *)`, `PowerShell(git commit *)`, `PowerShell(git push *)`, `PowerShell(git merge *)`, `PowerShell(git pull *)`, `PowerShell(git rebase *)`, `PowerShell(git cherry-pick *)`, `PowerShell(git revert *)`, `PowerShell(git reset *)`, `PowerShell(git tag *)`, `PowerShell(git clean *)`, `PowerShell(git apply *)`, `PowerShell(git filter-branch *)`, `PowerShell(git filter-repo *)` | Publicar, mesclar, criar tags ou reescrever o histórico é feito só pelo desenvolvedor. As regras com `PowerShell(...)` repetem as do Git porque no Windows o Claude Code pode usar PowerShell em vez de Bash. `git -C` é bloqueado porque permite executar o Git em outra pasta e driblar estas regras; `gh` repete as mesmas operações pela CLI do GitHub. |
| Sistema e serviços | `Bash(sudo *)`, `Bash(rm -rf *)`, `Bash(wrangler *)`, `Bash(vercel *)`, `Bash(netlify *)`, `Bash(railway *)`, `Bash(flyctl *)`, `Bash(heroku *)`, `Bash(gcloud *)`, `Bash(aws *)`, `Bash(az *)`, `Bash(docker push *)`, `Bash(kubectl *)` | `sudo`, a exclusão recursiva e as ferramentas de hospedagem e nuvem mexem no sistema ou na produção: o agente nunca faz deploy. |
| Edição | `Edit(/AGENTS.md)`, `Edit(/DESIGN.md)`, `Edit(/README.md)`, `Edit(/CLAUDE.md)`, `Edit(/CLAUDE.local.md)`, `Edit(/_planejamento/README.md)`, `Edit(/_planejamento/modelos/**)`, `Edit(/.claude/**)`, `Edit(/.git/**)`, `Edit(**/.env)`, `Edit(**/.env.local)`, `Edit(**/.env.*.local)`, `Edit(**/.env.development)`, `Edit(**/.env.production)`, `Edit(**/.env.staging)`, `Edit(**/.env.test)`, `Edit(**/.dev.vars)` | Os documentos protegidos, os modelos internos, `.claude/` e `.git/` são mantidos pelo desenvolvedor. `CLAUDE.md` e `CLAUDE.local.md` não são criados porque fariam o Claude Code deixar de ler o `AGENTS.md`. Os arquivos de segredos (`.env` e suas variantes, `.dev.vars`) nunca são editados. |
| Leitura | `Read(**/.env)`, `Read(**/.env.local)`, `Read(**/.env.*.local)`, `Read(**/.env.development)`, `Read(**/.env.production)`, `Read(**/.env.staging)`, `Read(**/.env.test)`, `Read(**/.dev.vars)`, `Read(**/*.pem)`, `Read(**/id_rsa*)`, `Read(**/id_ed25519*)` | Os arquivos de segredos e as chaves privadas não são lidos. As variantes de `.env` são listadas uma a uma em vez de usar `.env.*` para que o `.env.example`, que é versionado sem segredos, continue legível. O hook `proteger-segredos.sh` cobre as demais variantes. |

## 6. Hooks

Os dois hooks são scripts de shell POSIX sem dependências. Rodam com `sh` no macOS e no Linux, e com Git Bash no Windows (o Git para Windows o instala e o Claude Code o usa para executar os hooks). Respondem com código 2 para bloquear, e o motivo chega ao agente; com código 0 não fazem objeção. **Falham fechados:** se algo inesperado acontecer dentro do script, bloqueiam a ação.

| Hook | O que revisa | O que bloqueia |
| :--- | :----------- | :------------- |
| `proteger-segredos.sh` | Ferramentas de leitura, edição e busca, e comandos de Bash ou PowerShell | Qualquer acesso a `.env` e suas variantes, `.dev.vars`, chaves privadas, certificados e arquivos de credenciais. `.env.example`, `.env.sample`, `.env.template` e `.env.dist` podem ser lidos porque são versionados sem segredos. |
| `restringir-documentos.sh` | A ferramenta de escrita e os comandos que escrevem arquivos | A **criação** de um `.md` nas zonas de documentação que não bate com nenhum padrão de `documentos-permitidos.md`. Editar um arquivo que já existe sempre é permitido. |

**Teste rápido** a partir da raiz do repositório (no Windows, pelo Git Bash). O primeiro deve responder `2` e o segundo `0`:

```bash
printf '%s' '{"tool_name":"Read","tool_input":{"file_path":".env"}}' | sh .claude/hooks/proteger-segredos.sh; echo $?
printf '%s' '{"tool_name":"Read","tool_input":{"file_path":".env.example"}}' | sh .claude/hooks/proteger-segredos.sh; echo $?
```

**Aprovar um documento novo:** adicione o padrão dele em `hooks/documentos-permitidos.md` e na tabela «Documentos permitidos» do `AGENTS.md`. Se o documento fica em `_planejamento/` e você quer que o agente o edite sem consulta, adicione também a regra `Edit(...)` dele em `allow`.

## 7. Comandos

| Comando | O que faz | Fluxo completo |
| :------ | :-------- | :------------- |
| `/proxima-epica [XX]` | Fecha a épica com o diário de fechamento, revisa como especialista no stack e propõe as iterações da próxima. | `_planejamento/README.md`, seção 4.4 |
| `/iteracao XX-YY` | Executa uma iteração completa: pronta, implementação, verificação medida, diário e registro. | `AGENTS.md`, «Fluxo de trabalho por iteração» |
| `/auditar-epica XX` | Audita uma épica antes de fechá-la, em uma sessão nova, e registra os achados. | `_planejamento/README.md`, seção 4.6 |

## 8. Limites da proteção

- **As regras `Read` e `Edit` só governam as ferramentas de arquivos do Claude Code.** Não cobrem um programa que abre o arquivo por dentro (um script Python, um servidor de desenvolvimento que carrega o `.env`). O hook revisa o texto dos comandos, mas não consegue ver o que um programa faz ao ser executado.
- **Buscas recursivas.** Um `grep -r` a partir da raiz pode percorrer o `.env` sem nomeá-lo. Por isso o `.env` e suas variantes devem estar no `.gitignore`: a ferramenta de busca do Claude Code respeita esse arquivo, e o agente exclui os segredos nas suas buscas.
- **Sem shell, sem hooks.** Se a máquina não tiver `sh` nem Git Bash, os hooks não são executados e só restam as permissões do `settings.json`. Com o Git para Windows instalado, que o fluxo de trabalho já exige, isso não acontece.
- **Sem sandbox no Windows nativo.** O sandbox do Claude Code, que limitaria em nível de sistema os arquivos que os comandos leem, não existe no Windows nativo: ali as barreiras são as permissões, os hooks e a revisão do desenvolvedor.
- **Outros agentes.** Codex, Antigravity e outros não leem esta pasta. Para eles valem as regras do `AGENTS.md`, e o comando `/auditar-epica` detecta depois os documentos que não deveriam existir.
