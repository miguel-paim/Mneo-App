# Iteração 01-03 · Template base, Tailwind v4 e tradução

- **Épica:** 01 · Fundação
- **Estado:** Em revisão
- **Branch sugerida:** iteracao/01-03-template-tailwind-traducao
- **Depende de:** 01-01
- **Especificação:** —
- **RDA relacionados:** RDA-003, RDA-008, RDA-011
- **Achados que fecha:** —

## Objetivo

O app tem um template base em português, com o CSS compilado pelo Tailwind CSS v4 standalone e o sistema de tradução do Django funcionando, mostrado em uma página inicial simples.

## Escopo e entregas

- `templates/base.html` com `lang="pt-BR"`, *viewport*, título por bloco, link para `static/css/app.css` e um `<main>` com um único `h1` por página.
- `static/src/app.css` com `@import "tailwindcss"` e os tokens de cor e fonte já aprovados no `DESIGN.md` (seção 2.2 e famílias da seção 3). Os tokens pendentes ficam de fora.
- Página inicial em `/` (app `nucleo`) com textos marcados para tradução.
- Tradução ativa: `LANGUAGE_CODE = "pt-br"`, `TIME_ZONE = "America/Sao_Paulo"`, `USE_I18N` e `USE_TZ` ativos, `LOCALE_PATHS` e a pasta `locale/`.
- Fontes Bricolage Grotesque e Figtree em `woff2` auto-hospedadas.

## Decisões do desenvolvedor

- Paleta "Calmo e pontual" e tipografia Bricolage Grotesque + Figtree aprovadas (2026-12-09).
- Branch `iteracao/01-03-template-tailwind-traducao` aprovada (2026-12-11). Tailwind CSS standalone v4.3.5 e GNU gettext instalados no PC do desenvolvedor.

## Plano técnico

- **Tailwind:** o CLI standalone é um executável baixado pelo desenvolvedor, fora do repositório (está no `.gitignore`). O comando fica no `AGENTS.md`. Na v4 a configuração é toda em CSS: os tokens vão no bloco `@theme`, e o modo escuro redefine as variáveis em `@media (prefers-color-scheme: dark)`, como diz o `DESIGN.md`, seção 9. O Tailwind precisa enxergar os templates: use `@source` apontando para `templates/` e `apps/**/templates/`.
- **CSS compilado:** `static/css/app.css` é versionado no repositório, compilado com `--minify` (RDA-011). Ele não entra no `.gitignore`.
- **Fontes:** `@font-face` com `font-display: swap` e arquivos em `static/fonts/`, com a licença OFL junto.
- **Tradução:** todos os textos do template base e da página inicial com `{% translate %}`. Rodar `makemessages -l pt_BR` deve gerar o `.po` sem erros. O GNU gettext precisa estar instalado.
- **Padrões que se aplicam:** HTML semântico, nenhum recurso externo em tempo de execução, nenhum valor arbitrário fora dos tokens.

## Tarefas

1. Configurar idioma, fuso horário, `USE_I18N`, `USE_TZ`, `LOCALE_PATHS`, `TEMPLATES` e `STATICFILES_DIRS` em `base.py`.
2. Criar `templates/base.html` com os blocos de título e conteúdo e todos os textos marcados para tradução. Depende da 1.
3. Criar `static/src/app.css` com `@import "tailwindcss"`, `@source`, os tokens de cor aprovados (claro e escuro) e as famílias de fonte.
4. Adicionar as fontes em `static/fonts/` com `@font-face` e os arquivos de licença. Depende da 3.
5. Criar a view e o template da página inicial em `/`, herdando do base. Depende da 2.
6. Compilar o CSS com o CLI standalone e verificar que as classes usadas aparecem no arquivo gerado. Depende de 3 e 5.
7. Rodar `makemessages -l pt_BR` e escrever um teste que confirma que a página inicial responde 200 com `lang="pt-BR"`. Depende da 5.
8. Verificar a página em 360 px (celular), 768 px (tablet) e 1280 px (PC), nos modos claro e escuro, e registrar no diário.

## Critérios de aceitação

- [x] `GET /` responde 200 e o HTML tem `<html lang="pt-BR">` e um único `<h1>`, verificado por teste automatizado.
- [x] O CLI do Tailwind gera `static/css/app.css` sem erros, e o arquivo contém as variáveis `--color-primaria` e `--color-em-breve`.
- [x] `uv run python manage.py makemessages -l pt_BR` gera `locale/pt_BR/LC_MESSAGES/django.po` com os textos da página inicial.
- [x] Nenhuma requisição a domínios externos ao carregar `/` (verificado na aba de rede do navegador ou com uma busca por `http` nos templates e no CSS).
- [x] Contraste do texto da página inicial conforme a tabela do `DESIGN.md`, nos dois modos (verificado com axe ou Lighthouse).

## Tarefas do desenvolvedor

1. Baixar o executável standalone do Tailwind CSS v4 para o seu sistema operacional.
2. Instalar o GNU gettext.

## Fora do escopo

- Componentes, navegação e tokens pendentes do `DESIGN.md` (Épica 02).

## Dados necessários

### Do negócio

- Nenhum.

### Do desenvolvedor

- Nenhum. Os tokens pendentes do `DESIGN.md` não bloqueiam esta iteração.
