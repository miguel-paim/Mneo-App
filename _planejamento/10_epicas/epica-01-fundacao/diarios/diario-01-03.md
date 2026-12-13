# Diário 01-03 · Template base, Tailwind v4 e tradução

- **Data:** 2026-12-12
- **Agente:** Claude (claude-sonnet-5-5), sessão na nuvem a pedido do desenvolvedor
- **Branch:** iteracao/01-03-template-tailwind-traducao
- **Estado final:** Em revisão

## Resumo

O app tem um template base em português, um CSS compilado pelo Tailwind CSS v4 com todos os tokens aprovados no `DESIGN.md` (claro e escuro), as três fontes auto-hospedadas e uma página inicial em `/`. Os textos passam pelo sistema de tradução e o catálogo `pt_BR` foi gerado. **O CSS compilado foi gerado aqui com o CLI do Tailwind v4.3.5 instalado por npm**, porque o executável standalone não está acessível ao ambiente da sessão. O desenvolvedor confere no PC, com o standalone da mesma versão, que o resultado é idêntico (veja «Revisão manual»).

## Arquivos criados ou modificados

| Arquivo | Mudança |
| :------ | :------ |
| `config/settings/base.py` | `TEMPLATES` com a pasta `templates/`, `STATICFILES_DIRS` e `LOCALE_PATHS` |
| `templates/base.html` | Documento base: `lang="pt-BR"`, viewport, bloco de título, link «Pular para o conteúdo» e `<main>` com o bloco de conteúdo |
| `apps/nucleo/templates/nucleo/inicio.html` | Página inicial com um único `h1` |
| `apps/nucleo/views.py`, `urls.py` | View `inicio` na rota `/` |
| `static/src/app.css` | Fonte do CSS: `@font-face`, tokens do `DESIGN.md` em `@theme`, modo escuro e foco visível |
| `static/css/app.css` | CSS compilado com `--minify` (7,6 KB), versionado (RDA-011) |
| `static/fonts/` | Bricolage Grotesque 600, Figtree 400 e 600 (`woff2`, só o subconjunto latino) e as licenças OFL |
| `locale/pt_BR/LC_MESSAGES/django.po` | Catálogo gerado por `makemessages` |
| `apps/nucleo/tests.py` | Testes da página inicial e dos recursos externos |
| `.gitattributes` | Força o fim de linha LF em todo o repositório (veja «Resultado da revisão manual») |

### Para que serve cada peça

- **Template base:** toda página futura herda dele e só preenche o título e o conteúdo. Assim o cabeçalho, o idioma e o CSS ficam num lugar só.
- **Tailwind v4:** a configuração é o próprio CSS. O bloco `@theme` define as cores e fontes do `DESIGN.md` como variáveis, e as classes (`bg-fundo`, `text-texto-secundario`) as usam. No modo escuro, só as variáveis mudam; as classes continuam iguais.
- **`@theme static`:** mantém todas as variáveis no CSS compilado, mesmo as que nenhuma tela usa ainda (como `em-breve`).
- **Catálogo `.po`:** é a lista dos textos traduzíveis. Como o texto original já está em português, o `pt_BR` serve de base: quando o espanhol e o inglês chegarem, cada idioma ganha o seu `.po`.

## Verificação

- `uv run python manage.py test` (MariaDB 10.11.14 da sessão): 22 testes OK, sendo 5 novos.
- `check`: sem erros. `ruff check` e `ruff format --check`: sem pendências.
- CSS: `static/css/app.css` tem `--color-primaria`, `--color-em-breve`, `--font-display` e `--font-texto`; `.max-w-conteudo` e `.sr-only` presentes. Nenhum valor arbitrário nas classes dos templates.
- `makemessages -l pt_BR`: gerou `django.po` com os textos da página («Tarefas e avisos que chegam na hora certa.», «O app ainda está em construção.», «Pular para o conteúdo»).
- Navegador (Chromium via Playwright) nos três tamanhos e nos dois modos, com o servidor de desenvolvimento:

  | Largura | Claro | Escuro |
  | :------ | :---- | :----- |
  | 360 px | sem violações, sem rolagem horizontal | sem violações, sem rolagem horizontal |
  | 768 px | sem violações, sem rolagem horizontal | sem violações, sem rolagem horizontal |
  | 1280 px | sem violações, sem rolagem horizontal | sem violações, sem rolagem horizontal |

  Em cada uma das seis combinações, o axe-core (regras WCAG 2.0, 2.1 e 2.2 nível A e AA, e boas práticas, incluindo contraste de cor) deu 0 violações, nenhuma requisição saiu do endereço local, nenhuma resposta teve erro e as três fontes carregaram (`document.fonts`).
- Olhei as capturas de 360 px (claro) e 1280 px (escuro): título, subtítulo e texto auxiliar legíveis, conteúdo limitado a 720 px e centralizado no desktop.

## Critérios de aceitação

- [x] `GET /` responde 200 com `<html lang="pt-BR">` e um único `<h1>` (`InicioTests`).
- [x] O CLI gera `static/css/app.css` sem erros ("Done in 45ms") e o arquivo contém `--color-primaria` e `--color-em-breve` (`test_css_compilado_traz_os_tokens_do_design`).
- [x] `makemessages -l pt_BR` gera `locale/pt_BR/LC_MESSAGES/django.po` com os textos da página inicial.
- [x] Nenhuma requisição externa ao carregar `/`: zero requisições fora do servidor local na verificação com o navegador, e testes que buscam endereços externos nos templates e no CSS.
- [x] Contraste conforme o `DESIGN.md` nos dois modos: 0 violações de `color-contrast` do axe nos seis cenários.

## Diferenças entre o planejado e o encontrado

- **Quem compilou o CSS:** o plano previa o CLI standalone; usei o pacote npm `@tailwindcss/cli` 4.3.5, que é o mesmo motor da versão do standalone do desenvolvedor. O projeto continua sem Node: o npm foi só uma ferramenta desta sessão, e o link temporário `node_modules` que o CLI exigia foi removido antes do commit.
- **Sem valor arbitrário:** a largura máxima de 720 px do `DESIGN.md` virou o token `--container-conteudo` e a classe `max-w-conteudo`, em vez de `max-w-[720px]`.
- **Escala de cores e tamanhos fechada:** o `@theme` remove as cores, tamanhos de texto e fontes padrão do Tailwind (`--color-*: initial` e equivalentes), para que só existam os tokens do `DESIGN.md`.
- **Fontes:** só o subconjunto latino, que cobre o português (inclui ç, ã, é e a pontuação). Se uma tela precisar de outro alfabeto, entra outro arquivo.
- **`lang` fixo:** `<html lang="pt-BR">` está escrito no template. Quando o espanhol e o inglês entrarem, passa a vir do idioma ativo.
- **Link «Pular para o conteúdo»:** não estava no plano; é prática de acessibilidade (WCAG 2.4.1), só aparece ao focar com o teclado.

## Não foi possível verificar

- Que o executável standalone gera exatamente o mesmo `app.css`. Passo manual abaixo.
- `compilemessages`: não é necessário agora, porque o idioma do código-fonte já é o `pt_BR`. Fica para quando houver uma tradução real.

## Revisão manual do desenvolvedor

No PC, na branch `iteracao/01-03-template-tailwind-traducao` (depois de `git fetch` e `git switch`):

1. Recompile com o seu executável: `.\tailwindcss.exe -i static/src/app.css -o static/css/app.css --minify`. O resultado deve ser idêntico ao meu (compare com `git diff --word-diff=porcelain static/css/app.css`, sem linhas `+` ou `-`).
2. `uv run --env-file .env python manage.py test`: deve mostrar 22 testes OK.
3. `uv run --env-file .env python manage.py runserver` e abra <http://127.0.0.1:8000/>: título «Mneo», frase em destaque e o texto auxiliar em cinza. Reduza a janela até a largura de um celular e, nas configurações do Windows, alterne entre o tema claro e o escuro: as cores devem mudar sozinhas.
4. `uv run --env-file .env python manage.py makemessages -l pt_BR --no-location --no-obsolete` (usa o gettext instalado): deve terminar sem erros, e `git status` deve continuar limpo.

## Resultado da revisão manual

No PC do desenvolvedor (Windows 11):

- Recompilação com o standalone v4.3.5: «Done in 266ms»; o arquivo gerado tem os mesmos 7629 bytes e `git diff --word-diff=porcelain` não mostrou nenhuma palavra diferente. O conteúdo é idêntico ao do `app.css` commitado.
- O Git marcou o arquivo como modificado só por causa da conversão de fim de linha do Windows (`LF will be replaced by CRLF`).
- `test`: 22 testes OK. `runserver`: página `/`, CSS e as três fontes carregaram com 200; `/favicon.ico` deu 404, esperado até a Épica 02. `makemessages -l pt_BR` terminou sem erro.
- O `makemessages` rodado no Windows reescreveu o `django.po` com caminhos `.\apps\...` e outra data de geração, uma diferença sem mudança de texto. O desenvolvedor descartou a mudança. Para não se repetir, regenerei o catálogo com `--no-location --no-obsolete` (sem as linhas de caminho), e duas execuções seguidas deram arquivos idênticos. Proposta P-002 registrada em `propostas-documentos-protegidos.md`.
- Havia um arquivo extra `tailwindcss.exe.exe`, criado ao renomear com a extensão oculta; o desenvolvedor o apagou.

## Decisões tomadas

- `.gitattributes` com `* text=auto eol=lf` aprovado pelo desenvolvedor: com `core.autocrlf` ligado no Windows, os scripts `.sh` de `.claude/hooks` seriam baixados com CRLF e o Bash não os executaria; o `app.css` e o `.po` também apareciam como modificados sem mudança real.
- Tokens e escala do `DESIGN.md` aplicados como estão, sem valores novos. O seletor `[data-tema="escuro"]` ficou preparado, como a seção 9 do `DESIGN.md` pede, mas ainda não há botão que o use.
- Aviso do `.gitignore`: o nome `tailwindcss` ignora o executável, mas não a pasta `static/css/`.

## Pendências e riscos

- A proposta P-002 (comando do `makemessages` com `--no-location --no-obsolete` no `AGENTS.md`) segue pendente de decisão.
- Depois de baixar o `.gitattributes`, o desenvolvedor roda `git add --renormalize .` e `git status` no PC para o Git reaplicar os fins de linha; o `status` deve ficar limpo.

## Revisão

- **Resultado frente ao objetivo:** cumprido: o app tem template base, CSS compilado, tradução ativa e página inicial, verificados em três tamanhos e dois modos.
- **O que aprendemos:** o ambiente da sessão não alcança o download do Tailwind standalone, mas o npm entrega o mesmo motor; o passo de conferência no PC mantém a regra de que o `app.css` vem do executável do projeto.
- **O que muda para o que vem a seguir:** a 01-04 pode publicar o `app.css` versionado sem depender de Node; a Épica 02 troca a página inicial provisória pelas telas de cadastro e login.

## Commit sugerido

`Épica 1 - Iteração 01-03: cria o template base, o CSS com Tailwind v4, as fontes e a tradução`
