# AGENTS.md · Mneo

Instruções de trabalho para qualquer agente de IA (Claude Code, Antigravity, Codex ou outro) que colabore neste repositório. Este arquivo é a entrada principal.

---

## 1. Contexto em 30 segundos

- **Cliente:** projeto próprio. O desenvolvedor é também o dono do produto.
- **Objetivo:** centralizar tarefas, agenda, hábitos e avisos em um único app web, com avisos que chegam na hora certa e sem excesso de notificações.
- **Escopo:** a primeira versão publicável (MVP) cobre contas de usuário, tarefas, agenda com recorrência e avisos (Web Push e e-mail). Notas, checklists, grade semanal, WhatsApp, voz e o restante ficam no backlog de `registro-pendencias.md`. O que não está no backlog nem em uma iteração está fora do escopo.
- **Domínio:** `mneo-app.alwaysdata.net` (subdomínio do Alwaysdata).
- **Desenvolvedor responsável:** Miguel Paim · <https://github.com/miguel-paim>.

## 2. Documentos protegidos

`AGENTS.md`, `DESIGN.md`, `README.md` (raiz), `_planejamento/README.md`, `_planejamento/modelos/` e `.claude/` são a referência estável do projeto. **Não os edite.**

Se achar que algum deles deveria mudar, registre a proposta em `_planejamento/00_produto/propostas-documentos-protegidos.md` (crie o arquivo com o modelo, se ainda não existir), com:

1. O arquivo e a seção.
2. O texto atual, copiado literalmente, e o texto que você propõe.
3. Por que a mudança convém e o que acontece se ela não for feita.

O desenvolvedor decide e faz a edição. Enquanto isso, siga o documento como está.

## 3. Documentos permitidos

Nas zonas de documentação (a raiz, `_planejamento/`, `docs/` e `.claude/`) só existem estes arquivos `.md`. **Não crie nenhum outro:** nada de registros de prompts, notas de sessão, rascunhos, resumos ou cópias de trabalho. Todo documento novo parte do seu modelo em `_planejamento/modelos/`.

| Documento | Caminho |
| :-------- | :------ |
| Entrada para agentes, design e vitrine | `AGENTS.md`, `DESIGN.md`, `README.md` |
| Configuração do Claude Code | `.claude/README.md`, `.claude/commands/*.md`, `.claude/hooks/documentos-permitidos.md` |
| Guia e modelos do planejamento | `_planejamento/README.md`, `_planejamento/modelos/*.md` |
| Produto, registro, arquivo e decisões | `_planejamento/00_produto/produto.md`, `registro-pendencias.md`, `registro-arquivo.md`, `decisoes.md` |
| Propostas a documentos protegidos | `_planejamento/00_produto/propostas-documentos-protegidos.md` |
| Auditorias | `_planejamento/00_produto/auditoria-tecnica.md`, `_planejamento/00_produto/auditorias/auditoria-*.md` |
| Épicas, iterações e diários | `_planejamento/10_epicas/epica-*/definicao-epica-*.md`, `epica-*/iteracao-*.md`, `epica-*/diarios/diario-*.md` |
| Especificações | `_planejamento/20_especificacoes/spec-*.md` |

`*` substitui qualquer texto dentro de um mesmo nível de pasta. A lista completa fica em `.claude/hooks/documentos-permitidos.md`. Se achar que falta um documento, proponha em «Propostas fora do escopo» de `registro-pendencias.md`. Nunca o crie.

## 4. Ordem de leitura obrigatória antes de trabalhar

1. `_planejamento/00_produto/registro-pendencias.md`: backlog, o que está pendente e qual é a iteração ativa. É a fonte única de verdade do trabalho.
2. O arquivo da iteração ativa em `_planejamento/10_epicas/<epica>/`.
3. A especificação que a iteração implementa, em `_planejamento/20_especificacoes/`.
4. `_planejamento/00_produto/decisoes.md`: RDA vigentes. Não contradiga um RDA aceito.
5. `DESIGN.md`: fonte de verdade do design. Leia sempre que a tarefa tocar a interface.
6. `README.md` (raiz): descrição do projeto e da arquitetura.
7. `_planejamento/README.md`: estrutura do planejamento, ciclos de trabalho, convenções e regras de manutenção. Os modelos ficam em `_planejamento/modelos/`.
8. O resto de `_planejamento/`, conforme a tarefa: `produto.md` em caso de dúvida de escopo ou tom, `auditoria-tecnica.md` se a iteração fecha achados e os diários anteriores da mesma épica, na pasta `diarios/`.

Se houver conflito entre esses documentos, pare e pergunte.

## 5. Stack e versões

- Python 3.12 com **uv** (`pyproject.toml` e `uv.lock`). Django 5.2 LTS, monólito MVT: as views renderizam templates do Django.
- MariaDB 11.8 no Alwaysdata e no desenvolvimento local, com o backend `django.db.backends.mysql` e o driver `mysqlclient`. Nunca SQLite nem outra versão local, para que as migrações e as consultas se comportem igual nos dois ambientes.
- Front-end: HTML5, JavaScript ES6+ sem framework, em módulos nativos, e Tailwind CSS v4 compilado com o CLI standalone. Não há Node.js no projeto.
- Avisos em segundo plano: uma tarefa agendada do Alwaysdata roda um comando de gerenciamento do Django a cada minuto. Não há Celery nem Redis.
- Hospedagem: Alwaysdata. Cada push na `main` do repositório `miguel-paim/Mneo-App` dispara o workflow `.github/workflows/deploy.yml` (GitHub Actions), que publica por SSH.

## 6. Comandos

```bash
uv sync                                         # instala as dependências do uv.lock
uv run python manage.py runserver               # servidor local
uv run python manage.py check                   # verificação do Django (obrigatória)
uv run python manage.py test                    # testes (obrigatórios os pertinentes)
uv run python manage.py makemigrations          # cria migrações após mudar um model
uv run python manage.py migrate                 # aplica migrações (sempre com consulta)
uv run python manage.py enviar_avisos           # processa os avisos vencidos (o cron roda isto)
uv run python manage.py makemessages -l pt_BR   # extrai textos traduzíveis
uv run ruff check . && uv run ruff format .     # lint e formatação
tailwindcss -i static/src/app.css -o static/css/app.css --watch   # compila o CSS durante o desenvolvimento
tailwindcss -i static/src/app.css -o static/css/app.css --minify  # versão final, antes de cada commit
```

Use sempre **uv**. Nunca use pip, poetry ou outro gerenciador. Não deixe servidores de desenvolvimento rodando ao terminar.

## 7. Limites de atuação

**Proibido (só o desenvolvedor faz):**

- `git commit`, `git push`, `git merge`, `git pull`, `git rebase`, `git reset`, `git tag` e qualquer operação que reescreva ou publique histórico, também pelo PowerShell.
- Fazer deploy ou modificar a configuração da hospedagem, do DNS ou de serviços externos (painel do Alwaysdata, tarefas agendadas do Alwaysdata, servidor de e-mail, chaves VAPID, Meta/WhatsApp).
- Editar os documentos protegidos (seção 2) e `.git/`, ou criar `CLAUDE.md` ou `CLAUDE.local.md`.
- Ler, buscar ou editar arquivos com segredos: `.env` e suas variantes, chaves privadas e arquivos de credenciais. Exclua sempre esses arquivos das buscas. `.env.example` pode ser lido.
- Rodar comandos contra o banco de produção ou abrir o console do banco (`mysql`, `mariadb`, `dbshell`, `flush`).
- Criar arquivos `.md` que não estejam na lista de documentos permitidos (seção 3).

**Exige consulta prévia:**

- Criar ou trocar de branch. Proponha o nome no formato `iteracao/XX-YY-descricao-curta` (ou `correcao/descricao-curta`) e espere a aprovação.
- Editar arquivos de configuração (`config/settings/`, `pyproject.toml`, `manage.py`, migrações já existentes, `.github/workflows/`) e `.env.example`.
- Instalar, atualizar ou remover dependências. Toda dependência nova precisa justificar seu peso, a alternativa sem dependência e, se for estrutural, um RDA. O código do projeto é proprietário: a licença da dependência precisa permitir uso em produto fechado (MIT, BSD, Apache-2.0, ISC e OFL permitem; GPL e AGPL nunca entram sem decisão do desenvolvedor).
- Aplicar migrações (`migrate`), criar superusuários ou rodar `collectstatic`.
- Apagar ou mover arquivos.

**Permitido sem consulta:** editar código Python, templates, `static/` e testes; editar os documentos vivos de `_planejamento/` da seção 3 (menos `_planejamento/README.md` e `modelos/`); rodar os comandos da seção 6, exceto os que exigem consulta; ler o repositório, menos os arquivos com segredos.

No Claude Code, `.claude/settings.json` e seus hooks aplicam esses limites. `.claude/README.md` explica cada regra.

## 8. Regras de conteúdo

1. Todo texto visível e toda a documentação estão em **português do Brasil**, tratando o usuário por **você**, em linguagem simples e direta, sem anglicismos desnecessários. O produto será traduzido para espanhol e inglês: **todo texto visível passa pelo sistema de tradução do Django** (`gettext`, `{% translate %}`, `{% blocktranslate %}`). Nenhum texto fica fixo no código ou no JavaScript sem passar por ele.
2. **Não invente dados.** Textos legais (política de privacidade, termos), endereço de contato e qualquer afirmação sobre o produto precisam ser confirmados pelo desenvolvedor.
3. Se faltar um dado, use um marcador explícito: `PENDENTE_NEGOCIO` para dados do produto ou do negócio e `PENDENTE_DESENVOLVEDOR` para decisões técnicas ou de design. Registre o marcador em `registro-pendencias.md`. Nunca publique um dado de enchimento que pareça real.
4. **Não invente resultados.** Um teste que você não rodou, uma medição que não fez ou um estado que não verificou não se escreve como fato.
5. Nomes de arquivos e pastas em ASCII: minúsculas, hífens, sem acentos nem ç.

## 9. Regras técnicas

1. **Uma app do Django por módulo do negócio**, dentro de `apps/` (`contas`, `tarefas`, `agenda`, `avisos`, `nucleo`). Uma app não importa models de outra para escrever neles: chama o serviço dela.
2. **Lógica de negócio fora das views**, em `services.py` ou em métodos do model. As views validam a entrada, chamam o serviço e renderizam.
3. **Datas e horários:** `USE_TZ = True`, tudo é salvo em UTC e exibido no fuso horário do perfil do usuário (padrão `America/Sao_Paulo`). Nunca use `datetime.now()`: use `django.utils.timezone.now()`.
4. **Migrações** versionadas, uma por mudança coerente, e nunca editadas depois de aplicadas em qualquer ambiente.
5. **Configuração** em `config/settings/` (`base.py`, `dev.py`, `prod.py`), lida de variáveis de ambiente. `DEBUG = False` fora do desenvolvimento.
6. **Segurança:** CSRF ativo em todo formulário e em toda requisição `fetch` que altera dados; toda consulta é filtrada pelo dono (`request.user`), e um recurso de outro usuário responde 404, não 403, para não revelar que ele existe. Cabeçalhos de segurança e cookies seguros em produção.
7. **Dados pessoais (LGPD):** os logs não registram conteúdo de tarefas, e-mails nem localização, apenas IDs e estados. Fotos, áudios e localização só entram com a especificação aprovada da funcionalidade que os usa.
8. **Front-end:** HTML semântico e um único `h1` por página. O app funciona sem JavaScript nas telas de formulário, e o JavaScript melhora a experiência (calendário, ações rápidas, push). Não há CDN nem recursos de terceiros em tempo de execução: fontes e ícones são auto-hospedados.
9. **Acessibilidade:** WCAG 2.2 AA, foco visível, alvos de toque de 44 × 44 px, `prefers-reduced-motion` respeitado, rótulos em todos os campos. Mobile first a partir de 360 px.
10. **Tailwind:** os tokens do `DESIGN.md` vivem no `@theme` de `static/src/app.css`. Não use cores ou tamanhos arbitrários (`bg-[#…]`) fora desses tokens. O CSS compilado (`static/css/app.css`) é versionado, porque o servidor não compila CSS: toda mudança em templates ou em `static/src/` termina com a compilação `--minify`. Ele nunca é editado à mão.
11. **Avisos:** o comando `enviar_avisos` é idempotente (rodar duas vezes no mesmo minuto não envia duplicado) e termina em menos de 50 segundos, para não se sobrepor à execução seguinte do cron.

## 10. Padrões de qualidade

Trabalhe como um **desenvolvedor sênior especialista em Python e Django**: o código que você entrega deve resistir à revisão de alguém que domina o ecossistema. Aplique estes padrões ao planejar, implementar e revisar.

**Gerais:**

1. Cada módulo, classe ou função tem uma única responsabilidade clara, e o nome diz o que ela faz.
2. Sem duplicação: o que se repete é extraído, a menos que extrair complique mais do que economiza.
3. Toda entrada externa é validada, todo erro é tratado no formato do projeto e nenhum segredo fica no código.
4. Toda mudança de comportamento leva seu teste ou sua verificação reproduzível, conforme a definição de concluído.
5. **Sem superengenharia.** Um padrão de projeto, uma camada ou uma dependência nova só entram se resolvem um problema real deste projeto, na proporção do seu tamanho. Na dúvida, escolha a solução mais simples que cumpre os critérios e explique a alternativa no diário.

**Do stack:**

1. Views enxutas que delegam a serviços ou a métodos do model.
2. Consultas sem N+1 (`select_related` e `prefetch_related`), com índices nos campos filtrados com frequência (dono, data de vencimento, próximo aviso).
3. Transações explícitas (`transaction.atomic`) nas operações que tocam várias tabelas, como concluir uma tarefa recorrente e gerar a próxima ocorrência.
4. Formulários do Django validam toda entrada, inclusive a dos endpoints JSON.
5. Permissões verificadas no servidor, nunca só no template.
6. Testes da lógica de negócio primeiro (recorrência, soneca, cálculo do próximo aviso, fusos horários), depois das views.

## 11. Fluxo de trabalho por iteração

1. Leia o registro e a iteração ativa (seção 4).
2. Confira a definição de pronta (seção 13.1). Se ela não for cumprida, não implemente: avise o desenvolvedor do que falta.
3. Proponha o nome da branch da iteração e espere a aprovação antes de criá-la.
4. Siga o plano técnico e as tarefas da iteração, aplicando os padrões de qualidade (seção 10). Implemente só o que os critérios de aceitação descrevem. Se encontrar trabalho fora do escopo, anote-o como proposta em `registro-pendencias.md` e não o faça.
5. Execute a iteração completa. Resolva sozinho tudo o que puder. Peça dados ao desenvolvedor só se, depois de tentar por todos os meios, não conseguir obtê-los. Nesse caso, preencha a seção «Evidência do desenvolvedor» da iteração, conforme `_planejamento/README.md`.
6. Verifique conforme a definição de concluído (seção 13.2).
7. Escreva o diário em `_planejamento/10_epicas/<epica>/diarios/` com `_planejamento/modelos/diario.md`, incluindo a revisão: resultado frente ao objetivo, o que se aprendeu e o que muda para o que vem depois.
8. Atualize na mesma passada o `registro-pendencias.md` (estado da iteração, linhas do backlog que ela cobriu e uma linha de histórico com o link do diário) e, se for o caso, a especificação, o `decisoes.md` e as auditorias. Não toque em documentos que o trabalho não afetou.
9. Deixe a iteração `Em revisão` e entregue ao desenvolvedor um resumo com os arquivos modificados e uma mensagem de commit sugerida no formato `Épica N - Iteração NN-NN: descrição`, em uma única linha de no máximo 200 caracteres, em português do Brasil. Conte os caracteres antes de entregar. Exemplo: `Épica 1 - Iteração 01-01: cria o projeto Django com uv e settings por ambiente`. O commit é feito pelo desenvolvedor.
10. Se era a última iteração da épica, na mesma entrega feche a épica e proponha as iterações da próxima, conforme a seção 4.4 de `_planejamento/README.md`: diário de fechamento, revisão como especialista no stack, proposta com nome e objetivo de cada iteração e espera da aprovação. Com a aprovação, gere todas as iterações da próxima épica de uma vez. O desenvolvedor também pode pedir isso a qualquer momento («planeje a próxima épica» ou `/proxima-epica`).

No Claude Code, `/iteracao XX-YY` percorre esses passos.

## 12. Mudanças e correções

Quando pedirem para corrigir um erro ou mudar algo que já existe:

1. Entenda o pedido. Se for um erro, reproduza-o antes de corrigir.
2. Identifique quais funcionalidades, componentes e documentos ele afeta.
3. Classifique com uma pergunta: **depois da mudança, a especificação e os RDA continuam descrevendo bem o sistema?**
   - **Sim, é menor** (o código não cumpria o especificado, um texto, um ajuste dentro do `DESIGN.md`): não toque na especificação. Adicione uma linha do tipo `Correção` ao backlog, implemente, verifique contra os critérios existentes e registre uma linha de histórico. Escreva um diário breve só se houve medições ou decisões que vale guardar.
   - **Não, é significativa** (muda o comportamento esperado, uma regra de negócio, o modelo de dados ou a arquitetura): atualize primeiro a especificação ou proponha um RDA. Se afetar um documento protegido, registre a proposta (seção 2). Espere a aprovação do desenvolvedor e trabalhe a mudança como uma iteração, com plano, tarefas e diário.
   - **Na dúvida**, pergunte antes de tocar no código.
4. Atualize só os documentos que a mudança afetou.
5. Se a correção não pertence à iteração ativa, o commit sugerido é `Correção: descrição`, com as mesmas regras de tamanho e idioma.

Os detalhes estão em `_planejamento/README.md`, seção 4.3.

## 13. Definição de pronta e de concluído

### 13.1 Pronta: antes de começar uma iteração

Uma iteração só está pronta para começar quando:

1. O objetivo cabe em uma ou duas frases.
2. Os critérios de aceitação podem ser verificados com um comando ou uma medição.
3. Se ela implementa uma especificação, a especificação está `Aprovada`.
4. As iterações das quais ela depende estão `Concluída`.
5. Os dados do negócio de que ela precisa estão confirmados, ou está combinado trabalhar com `PENDENTE_NEGOCIO` enquanto não chegam.
6. Ela cabe no tamanho máximo: um objetivo, revisável em cerca de 30 minutos e no máximo 8 tarefas. Se não couber, proponha dividi-la antes de começar.

Se alguma condição falhar, não comece: diga o que falta e proponha como resolver. Esta lista também é usada ao gerar as iterações de uma épica, para que elas já nasçam prontas.

### 13.2 Concluído: antes de deixar em revisão

Um trabalho só fica pronto para revisão (`Em revisão`) quando:

1. `uv run python manage.py check` termina sem erros, os testes pertinentes passam (`uv run python manage.py test`) e toda mudança de model tem sua migração criada.
2. A aplicação roda e você verificou a funcionalidade que tocou, em 360 px (celular), 768 px (tablet) e 1280 px (PC) se ela tem interface.
3. Cada critério de aceitação marcado tem sua evidência escrita: o comando, a medição ou a verificação feita e o resultado.
4. Os documentos afetados estão em dia, e só eles.
5. Você escreveu o diário (ou a linha de histórico, se for uma correção menor).

**Verificações recomendadas** (não são requisito; proponha quando a mudança justificar e diga que é uma recomendação): `ruff check` e `ruff format` sem alterações pendentes; teste de acessibilidade com axe ou Lighthouse nas telas novas; teste manual de push em Android e iOS quando a mudança tocar os avisos.

## 14. Quando parar e perguntar

- A iteração não cumpre a definição de pronta (seção 13.1).
- Falta um dado do negócio que bloqueia a tarefa.
- A tarefa contradiz um RDA, uma especificação aprovada, o `DESIGN.md` ou o escopo.
- Uma funcionalidade importante não tem requisitos claros, ou a especificação dela está em `Rascunho`.
- É preciso adicionar uma dependência, mudar a configuração ou criar uma branch.
- Convém mudar um documento protegido (seção 2) ou criar um documento que não está na lista (seção 3).
- A tarefa introduz um fator que muda a complexidade do projeto (uma integração nova, dados sensíveis novos como foto, áudio ou localização, pagamentos, um consumidor externo da API): proponha revisar o nível de processo.
- Uma mudança pioraria a pontualidade dos avisos, o contraste ou a acessibilidade, ou o tempo de execução do comando `enviar_avisos`.

## 15. Convenções dos endpoints JSON

O app não expõe uma API REST pública. Alguns endpoints internos respondem JSON para o JavaScript das próprias páginas (calendário, ações rápidas, inscrição no push). Eles seguem estas regras:

- **Rotas** sob `/app/api/`, em português, no plural e em kebab-case (`/app/api/tarefas/<id>/concluir/`). No máximo um nível de aninhamento.
- **Autenticação** pela sessão do Django, a mesma das páginas. Toda rota exige login e filtra pelo dono. Requisições que alteram dados exigem o token CSRF no cabeçalho `X-CSRFToken`.
- **Métodos:** `GET` para ler e `POST` para criar ou executar uma ação. `PATCH` e `DELETE` só quando a ação for de fato uma edição ou uma exclusão.
- **Respostas** em JSON com chaves em `snake_case`. Datas em ISO 8601 com fuso horário.
- **Erros** no formato `{"erro": {"codigo": "texto_curto", "mensagem": "Texto em português para o usuário", "campos": {"campo": ["mensagem"]}}}`, com 400 (validação), 401 (sem sessão), 404 (inexistente ou de outro usuário) e 405. As mensagens passam pelo sistema de tradução.
- **Validação** com formulários do Django. **Paginação** por `?pagina=` com no máximo 50 itens quando a lista puder crescer.
- **Documentação:** cada endpoint (método, rota, entrada, resposta e erros principais) é descrito na especificação da funcionalidade que o usa. Cada endpoint novo ou modificado é testado com o caso de sucesso, pelo menos um erro de validação e o acesso sem sessão e de outro usuário.

Se aparecer um consumidor externo (um app nativo, uma integração de terceiros), pare e proponha revisar o nível de processo: aí passa a valer um contrato OpenAPI.
