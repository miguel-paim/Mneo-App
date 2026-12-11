# Registro de Decisões Arquiteturais (RDA)

Consolidado das decisões técnicas do projeto. Regras em `_planejamento/README.md` (seção 5.3) e modelo em `_planejamento/modelos/rda.md`.

| RDA | Título | Estado |
| :-- | :----- | :----- |
| RDA-001 | Nível de processo | Aceito |
| RDA-002 | Monólito Django com MySQL e uv | Substituído parcialmente por RDA-010 |
| RDA-003 | Front-end com templates do Django, Tailwind v4 standalone e JavaScript sem framework | Aceito |
| RDA-004 | Hospedagem no Alwaysdata com deploy a partir do GitHub | Aceito |
| RDA-005 | Avisos em segundo plano com tarefa agendada do Alwaysdata | Aceito |
| RDA-006 | Autenticação com e-mail e senha e modelo de usuário próprio | Aceito |
| RDA-007 | Canais de aviso do MVP: Web Push e e-mail | Aceito |
| RDA-008 | Tradução preparada desde o início | Aceito |
| RDA-009 | Uma branch por iteração | Aceito |
| RDA-010 | MariaDB 11.8 em todos os ambientes | Aceito |
| RDA-011 | Deploy com GitHub Actions e CSS compilado versionado | Aceito |
| RDA-012 | E-mails pelo SMTP do Alwaysdata | Aceito |
| RDA-013 | Licença proprietária | Aceito |
| RDA-014 | Recorrência com python-dateutil e regras RRULE | Aceito |

---

## RDA-001 · Nível de processo

- **Data:** 2026-12-09
- **Estado:** Aceito

**Contexto:** o processo de trabalho (especificações, auditorias, plano técnico) é ajustado à complexidade do projeto, para não criar documentos que não agregam.
**Decisão:** nível **complexo**. Fatores: escopo funcional alto (muitas funcionalidades que se cruzam: recorrência, avisos, compartilhamento); dados pessoais sensíveis previstos (localização, fotos, áudios, remédios); autenticação com dados de terceiros nas listas compartilhadas; integrações externas (Web Push, e-mail e, depois, WhatsApp, um serviço pago); arquitetura com tarefas agendadas em segundo plano; Django é novo para o desenvolvedor (risco técnico médio); produto de longo prazo mantido com agentes de IA. Componentes ativos: backlog priorizado com dependências, uma especificação para cada funcionalidade (com cenários e casos de borda), plano técnico em toda iteração, auditoria de cada épica antes do fechamento, RDA com acompanhamento de substituições e `.claude/` com permissões, hooks e comandos.
**Alternativas consideradas:** nível médio, descartado porque os dados sensíveis somados às integrações e à autenticação exigem especificação e auditoria em todas as funcionalidades, não só nas que têm lógica.
**Consequências:** ficam de fora de propósito o contrato OpenAPI (o app não expõe API REST pública; os endpoints JSON internos são descritos nas especificações) e a linha de base de produção (o projeto ainda não está publicado). O nível é revisto se aparecer ou desaparecer um fator que o decidiu (um consumidor externo da API, pagamentos, mais pessoas no projeto).

---

## RDA-002 · Monólito Django com MySQL e uv

- **Data:** 2026-12-09
- **Estado:** Substituído parcialmente por RDA-010 (o banco é MariaDB 11.8, não MySQL)

**Contexto:** o sistema tem vários módulos (contas, tarefas, agenda, avisos e, depois, notas, hábitos, listas compartilhadas) e pode somar IA (linguagem natural, leitura de boletos). O desenvolvedor definiu a stack na descrição do projeto.
**Decisão:** Python 3.12 e Django 5.2 LTS em um monólito MVT, com uma app do Django por módulo do negócio em `apps/`. Banco MySQL (o oferecido pelo Alwaysdata) com o driver `mysqlclient`, também no desenvolvimento local. Dependências gerenciadas com `uv` (`pyproject.toml` e `uv.lock`).
**Alternativas consideradas:** FastAPI com front-end separado, descartado porque o produto precisa de autenticação, painel administrativo e páginas renderizadas, que o Django traz prontos; pip com `requirements.txt`, descartado porque o `uv` é mais rápido e gera um arquivo de bloqueio.
**Consequências:** um único deploy e um único banco. Django é novo para o desenvolvedor: as iterações da Épica 01 são pequenas e explicam o porquê de cada peça no diário. A escolha do banco e da versão foi detalhada no RDA-010.

---

## RDA-003 · Front-end com templates do Django, Tailwind v4 standalone e JavaScript sem framework

- **Data:** 2026-12-09
- **Estado:** Aceito

**Contexto:** a descrição do projeto define HTML5, JavaScript ES6+ e Tailwind CSS v4, dentro do monólito.
**Decisão:** páginas renderizadas pelos templates do Django. Tailwind CSS v4 compilado com o CLI standalone (um executável, sem Node.js), a partir de `static/src/app.css` para `static/css/app.css`. JavaScript em módulos nativos, sem framework e sem etapa de build, só onde melhora a experiência (calendário, ações rápidas, push, *service worker*).
**Alternativas consideradas:** Astro ou outro front-end separado, descartado porque duplicaria a autenticação e o deploy sem ganho para um app desse tipo; Tailwind via Node.js/PNPM, descartado porque obrigaria a ter Node.js no servidor e na máquina só para compilar o CSS.
**Consequências:** é preciso decidir como o CSS compilado chega à produção (versionado no repositório ou compilado no deploy). Ver «Decisões a tomar».

**Atualização 2026-12-10:** decidido no RDA-011: o `app.css` minificado é versionado.

---

## RDA-004 · Hospedagem no Alwaysdata com deploy a partir do GitHub

- **Data:** 2026-12-09
- **Estado:** Aceito

**Contexto:** o desenvolvedor escolheu o Alwaysdata, integrado ao repositório `miguel-paim/soon-app`.
**Decisão:** a aplicação (WSGI), o banco MySQL e a tarefa agendada dos avisos rodam no Alwaysdata. A branch `main` é a versão publicada. Segredos em variáveis de ambiente do servidor.
**Alternativas consideradas:** nenhuma; a hospedagem foi definida pelo desenvolvedor.
**Consequências:** o mecanismo exato do deploy (como o código chega, quando rodam `uv sync`, `migrate` e `collectstatic`, e como os estáticos são servidos) precisa ser confirmado na documentação do Alwaysdata na Iteração 01-04. O agente nunca faz deploy nem mexe no painel.

**Atualização 2026-12-10:** o mecanismo de deploy foi decidido no RDA-011 (GitHub Actions por SSH).

**Atualização 2026-12-10:** o repositório foi renomeado para `miguel-paim/Mneo-App` (<https://github.com/miguel-paim/Mneo-App.git>). O GitHub redireciona o endereço antigo, mas o remoto local e qualquer clone no servidor devem usar o novo.

**Atualização 2026-12-10:** o app fica no subdomínio gratuito `mneo-app.alwaysdata.net` (conta `mneo-app`). Um domínio próprio entra depois, como item do backlog; a troca muda só `ALLOWED_HOSTS` e `CSRF_TRUSTED_ORIGINS` nas variáveis de ambiente.

---

## RDA-005 · Avisos em segundo plano com tarefa agendada do Alwaysdata

- **Data:** 2026-12-09
- **Estado:** Aceito

**Contexto:** os avisos precisam disparar no horário mesmo com o app fechado.
**Decisão:** uma tarefa agendada do Alwaysdata roda a cada minuto o comando de gerenciamento `enviar_avisos`, que busca os avisos vencidos, envia pelo canal escolhido e marca cada um como enviado dentro de uma transação. O comando é idempotente e termina em menos de 50 segundos.
**Alternativas consideradas:** Celery com Redis, descartado no MVP porque exige um *worker* sempre ligado e um Redis, infraestrutura demais para quem está começando com Django; o volume esperado de avisos cabe em uma execução por minuto.
**Consequências:** a precisão máxima é de 1 minuto. Se o volume crescer a ponto de o comando passar de 50 segundos, este RDA é revisto (fila com Celery, ou várias execuções em paralelo por faixa de usuários).

---

## RDA-006 · Autenticação com e-mail e senha e modelo de usuário próprio

- **Data:** 2026-12-09
- **Estado:** Aceito

**Contexto:** o app precisa de contas individuais e, no futuro, de listas compartilhadas entre usuários.
**Decisão:** autenticação nativa do Django com e-mail e senha, com confirmação e recuperação de senha por e-mail. Um modelo de usuário próprio (`contas.Usuario`, com o e-mail como identificador) é criado antes da primeira migração, porque trocar o modelo de usuário depois que o banco já existe é uma migração difícil no Django.
**Alternativas consideradas:** login com Google via `django-allauth`, descartado no MVP para evitar mais uma dependência e a configuração no Google Cloud. Pode entrar no backlog depois.
**Consequências:** o app envia e-mails desde a Épica 02 (confirmação e recuperação), então o provedor de e-mail precisa ser definido antes dela (ver «Decisões a tomar»).

**Atualização 2026-12-10:** provedor definido no RDA-012 (SMTP do Alwaysdata).

**Atualização 2026-12-10:** a confirmação de e-mail é obrigatória antes do primeiro login, para garantir que a recuperação de senha e os avisos cheguem a um endereço real. Como os e-mails podem cair no spam (RDA-012), a tela de login oferece reenviar o link.

---

## RDA-007 · Canais de aviso do MVP: Web Push e e-mail

- **Data:** 2026-12-09
- **Estado:** Aceito

**Contexto:** o MVP precisa avisar o usuário fora do app. O WhatsApp é o canal desejado no longo prazo, mas é pago e exige aprovação de modelos de mensagem pela Meta.
**Decisão:** Web Push (padrão VAPID) com o app instalável como PWA, e e-mail como canal alternativo. O WhatsApp entra depois do MVP, com especificação e RDA próprios.
**Alternativas consideradas:** WhatsApp já no MVP, adiado pelo custo, pela aprovação de modelos e pelo risco de bloqueio com soluções não oficiais.
**Consequências:** no iPhone o push só funciona com o app instalado na tela inicial; a interface precisa explicar isso. A biblioteca de envio do Web Push é uma dependência nova, decidida na Épica 05.

**Atualização 2026-12-10:** o envio usa `pywebpush` (licença MPL-2.0, usada sem modificações, o que é compatível com o código proprietário do RDA-013). O app guarda as inscrições de cada aparelho num modelo próprio e remove a inscrição quando o serviço de push responde 404 ou 410. As chaves VAPID ficam em variáveis de ambiente. O `django-webpush` foi descartado por ser GPL-3.0. A dependência é adicionada com consulta na Iteração 05-04.

---

## RDA-008 · Tradução preparada desde o início

- **Data:** 2026-12-09
- **Estado:** Aceito

**Contexto:** o produto nasce em português do Brasil e será traduzido para espanhol e inglês.
**Decisão:** `LANGUAGE_CODE = "pt-br"`, `USE_I18N = True` e todo texto visível com `gettext` ou `{% translate %}` desde a primeira página, com os arquivos de tradução em `locale/`. Datas e números formatados pelo locale ativo.
**Alternativas consideradas:** escrever os textos fixos e traduzir depois, descartado porque revisar todos os templates mais tarde custa muito mais do que marcar cada texto ao escrevê-lo.
**Consequências:** o comando `makemessages` exige o GNU gettext instalado na máquina de desenvolvimento.

---

## RDA-009 · Uma branch por iteração

- **Data:** 2026-12-09
- **Estado:** Aceito

**Contexto:** o desenvolvedor escolheu trabalhar com uma branch por iteração.
**Decisão:** `iteracao/XX-YY-descricao-curta` para cada iteração e `correcao/descricao-curta` para correções fora de iteração. O agente propõe o nome e espera aprovação; o desenvolvedor faz commit, push e merge em `main`.
**Alternativas consideradas:** branch única `main` com uma tag antes de cada deploy, descartada pelo desenvolvedor.
**Consequências:** como `main` é a versão publicada, nada chega à produção sem o merge do desenvolvedor.

---

## RDA-010 · MariaDB 11.8 em todos os ambientes

- **Data:** 2026-12-10
- **Estado:** Aceito

**Contexto:** o RDA-002 previa MySQL. A documentação do Alwaysdata mostra que a nuvem pública oferece MariaDB (versões 10.11, 11.4 e 11.8); o MySQL propriamente dito só existe sob pedido na nuvem privada.
**Decisão:** MariaDB 11.8 em produção e no desenvolvimento local, com o backend `django.db.backends.mysql` e o driver `mysqlclient`. Conexão em produção pelo host `mysql-mneo-app.alwaysdata.net`, porta 3306, com conjunto de caracteres `utf8mb4`. Substitui a parte do RDA-002 que fala de MySQL.
**Alternativas consideradas:** MariaDB 11.4, descartado para não precisar migrar de versão logo no início; MySQL 8 local com MariaDB em produção, descartado porque diferenças entre os dois (tipos JSON, colações, comportamento de algumas consultas) apareceriam só em produção.
**Consequências:** o Django 5.2 suporta MariaDB 10.5 ou superior, então não há limitação conhecida. O desenvolvedor instala o MariaDB 11.8 localmente. Quando o Alwaysdata migrar a versão, a mudança é registrada como atualização deste RDA.

---

## RDA-011 · Deploy com GitHub Actions e CSS compilado versionado

- **Data:** 2026-12-10
- **Estado:** Aceito

**Contexto:** o Alwaysdata não puxa o código do GitHub sozinho. Ele oferece acesso SSH e um *hook* oficial de deploy por `git push` (repositório `alwaysdata/autodeploy-git-hook`), que só cobre `npm` e o restart do site. O Tailwind v4 standalone é um executável que não precisa existir no servidor se o CSS chegar pronto.
**Decisão:** um workflow do GitHub Actions (`.github/workflows/deploy.yml`) roda a cada push na `main`: entra por SSH no Alwaysdata, faz `git pull`, `uv sync`, `migrate` e `collectstatic` e reinicia o site pela API do Alwaysdata, parando no primeiro erro. As credenciais ficam nos Secrets do GitHub. O `static/css/app.css` é compilado com `--minify` pelo desenvolvedor e versionado no repositório.
**Alternativas consideradas:** `git push` para um repositório no servidor com o *hook* oficial adaptado, descartado porque exige um segundo *remote* e manter um script no servidor; deploy manual por SSH, descartado pelo risco de esquecer um passo; compilar o CSS no servidor, descartado porque obrigaria a manter o executável do Tailwind no Alwaysdata.
**Consequências:** o deploy fica registrado na aba Actions, e uma falha de migração interrompe a publicação antes do restart. Um CSS desatualizado no commit chega assim à produção: a regra de compilar antes do commit fica no `AGENTS.md`. O `uv` precisa estar instalado no servidor, e o modo de instalar é confirmado na Iteração 01-04.

---

## RDA-012 · E-mails pelo SMTP do Alwaysdata

- **Data:** 2026-12-10
- **Estado:** Aceito

**Contexto:** o app envia e-mails de confirmação de conta e de recuperação de senha desde a Épica 02 e, na Épica 05, avisos. A hospedagem já inclui um servidor SMTP.
**Decisão:** o Django envia pelo SMTP do Alwaysdata: host `smtp-mneo-app.alwaysdata.net`, porta 465 com SSL/TLS (`EMAIL_USE_SSL`) ou 587 com STARTTLS, autenticado com um endereço de e-mail criado na conta e a senha dele. Host, porta, usuário, senha e remetente vêm de variáveis de ambiente. No desenvolvimento local e nos testes, os e-mails usam o backend de console ou de memória do Django, sem envio real.
**Alternativas consideradas:** um serviço transacional (Brevo, Resend, Amazon SES), descartado no MVP para não somar mais uma conta e uma chave; fica como caminho se a entregabilidade for ruim.
**Consequências:** sem domínio próprio não há como configurar SPF e DKIM, então e-mails podem cair no spam do Gmail ou do Outlook; isso é medido nos testes reais da Épica 02. A configuração de SPF e DKIM entra junto com o item de domínio próprio no backlog. Trocar de provedor depois muda só as variáveis de ambiente. O endereço do remetente ainda é um dado pendente.

**Atualização 2026-12-10:** remetente definido: `Mneo <nao-responda@mneo-app.alwaysdata.net>` (variável `DEFAULT_FROM_EMAIL`). Os e-mails dizem que não devem ser respondidos e indicam o e-mail de contato, ainda pendente. Se o Alwaysdata não permitir uma caixa no subdomínio `alwaysdata.net`, a Iteração 02-03 registra isso e a decisão volta ao desenvolvedor.

**Atualização 2026-12-10:** e-mail de contato definido: `suporte@mneo-app.alwaysdata.net`, citado no rodapé dos e-mails e na política de privacidade. Ele vale nas mesmas condições do remetente.

## RDA-013 · Licença proprietária

- **Data:** 2026-12-10
- **Estado:** Aceito

**Contexto:** o Mneo é um produto próprio, e o repositório precisa dizer o que outras pessoas podem fazer com o código.
**Decisão:** licença proprietária, com todos os direitos reservados a Miguel Paim. O arquivo `LICENSE` na raiz traz o aviso de copyright e proíbe copiar, modificar, distribuir ou usar o código sem autorização por escrito.
**Alternativas consideradas:** MIT (permissiva) e AGPL-3.0 (aberta, com obrigação de publicar o código de versões oferecidas como serviço), descartadas porque o código é o próprio produto.
**Consequências:** as dependências de terceiros continuam com as licenças delas; antes de adicionar uma, o agente confirma que a licença permite uso em produto fechado (MIT, BSD, Apache-2.0, ISC e OFL permitem; GPL e AGPL exigem consulta). Os avisos de licença das fontes e dos ícones ficam junto dos arquivos, como diz o `DESIGN.md`. Se o repositório for público, o código fica visível, mas a licença não dá nenhum direito de uso.

## RDA-014 · Recorrência com python-dateutil e regras RRULE

- **Data:** 2026-12-10
- **Estado:** Aceito

**Contexto:** as tarefas repetem em ciclos diários, semanais e mensais e em regras como "toda 2ª terça" ou "todo dia 10", e esses cálculos têm casos difíceis (dia 31 em meses curtos, anos bissextos, "5ª semana" que não existe).
**Decisão:** a próxima ocorrência é calculada com `rrule` da biblioteca `python-dateutil` (licença Apache-2.0/BSD). A regra fica guardada na tarefa como texto no padrão RRULE (RFC 5545), por exemplo `FREQ=MONTHLY;BYDAY=TU;BYSETPOS=2`. O cálculo é feito no fuso do usuário e o resultado é convertido para UTC antes de ser gravado.
**Alternativas consideradas:** implementação própria, descartada porque exigiria escrever e testar à mão todos os casos difíceis.
**Consequências:** entra uma dependência de produção, adicionada com consulta na Iteração 04-02. O padrão RRULE facilita exportar ou sincronizar com Google Agenda e Outlook no futuro. As telas mostram a regra em português legível, nunca o texto RRULE cru; essa tradução é do próprio app.
