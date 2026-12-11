# DESIGN.md · Sistema de design do Mneo

Fonte única de verdade do design do projeto. Todos os valores foram aprovados pelo desenvolvedor; um valor que não estiver aqui não é inventado na implementação: pergunte.

---

## 1. Conceito visual

**Calmo e pontual.** *Mneo* vem do grego *mnēmē*, memória (a mesma raiz de "mnemônico"): o app lembra por você, na hora certa e sem alarde. A interface é serena, com cara de papel, e a cor quente aparece só no que está chegando. Quem abre o app deve saber em segundos o que vem a seguir, sem se sentir cobrado por um painel cheio de alertas.

Princípios:

1. **O próximo vem primeiro.** Cada tela destaca o que vence antes. O resto fica em segundo plano, com o texto secundário, porque o usuário costuma abrir o app com pressa e no celular.
2. **A cor quente é rara.** O âmbar marca só o que está próximo, e o vermelho só o que é crítico. Se tudo tiver destaque, nada terá.
3. **Calma não é falta de contraste.** Toda combinação de texto cumpre WCAG 2.2 AA nos dois modos, inclusive o texto secundário.

## 2. Cor

O app tem modo claro e escuro e segue `prefers-color-scheme` do sistema.

### 2.1 Superfícies

| Token | Claro | Escuro | Uso |
| :---- | :---- | :----- | :-- |
| `fundo` | `#FAF8F5` | `#121417` | Fundo das páginas |
| `superficie` | `#FFFFFF` | `#1B1F24` | Cartões, modais e barra de navegação |
| `divisoria` | `#E4E0D9` | `#2C3138` | Só linhas decorativas entre itens de uma lista. Nunca delimita um campo ou um controle, porque o contraste é baixo de propósito |
| `borda` | `#8A8594` | `#6B7079` | Bordas de campos de formulário, caixas de seleção e botão secundário. Tem pelo menos 3:1 com o fundo, o mínimo da WCAG para que um controle seja percebido |

### 2.2 Acento e texto

| Token | Claro | Escuro | Uso |
| :---- | :---- | :----- | :-- |
| `texto` | `#1C1B22` | `#ECEAE6` | Texto principal |
| `texto-secundario` | `#5B5866` | `#A6A3AD` | Metadados, datas, rótulos auxiliares |
| `primaria` | `#0E5E63` | `#5FC4C0` | Botão principal, links, item ativo da navegação |
| `primaria-hover` | `#0A4A4E` | `#86D6D2` | *Hover* do botão principal: escurece no claro e clareia no escuro |
| `sobre-primaria` | `#FFFFFF` | `#121417` | Texto e ícones sobre `primaria` |
| `em-breve` | `#F2A33A` | `#F2A33A` | Indicador do que vence em breve: ponto, barra lateral, fundo de selo com texto escuro |
| `critico` | `#B42318` | `#FF8A7A` | Atrasado, alerta crítico, erro de formulário, ação destrutiva |
| `critico-hover` | `#912018` | `#FFA799` | *Hover* do botão destrutivo |

### 2.3 Contraste

Contrastes medidos segundo a WCAG 2.2:

| Combinação | Razão | Resultado |
| :--------- | :---- | :-------- |
| `texto` sobre `fundo` (claro) | 16,12:1 | AAA |
| `texto-secundario` sobre `fundo` (claro) | 6,53:1 | AA |
| `sobre-primaria` sobre `primaria` (claro) | 7,50:1 | AAA |
| `primaria` sobre `fundo` (claro), links | 7,08:1 | AAA |
| `texto` sobre `em-breve` | 8,20:1 | AAA |
| `em-breve` sobre `fundo` (claro) | 1,97:1 | **Falha**: nunca como texto nem como único indicador sobre o fundo claro |
| `critico` sobre `fundo` (claro) | 6,20:1 | AA |
| Branco sobre `critico` (claro) | 6,57:1 | AA |
| `texto` sobre `superficie` (claro) | 17,08:1 | AAA |
| `texto-secundario` sobre `superficie` (claro) | 6,92:1 | AA |
| `primaria` sobre `superficie` (claro) | 7,50:1 | AAA |
| `critico` sobre `superficie` (claro) | 6,57:1 | AA |
| `borda` sobre `fundo` (claro) | 3,38:1 | AA para componentes (mínimo 3:1) |
| `borda` sobre `superficie` (claro) | 3,58:1 | AA para componentes |
| `sobre-primaria` sobre `primaria-hover` (claro) | 9,99:1 | AAA |
| Branco sobre `critico-hover` (claro) | 8,66:1 | AAA |
| `texto` sobre `fundo` (escuro) | 15,36:1 | AAA |
| `texto` sobre `superficie` (escuro) | 13,78:1 | AAA |
| `texto-secundario` sobre `superficie` (escuro) | 6,67:1 | AA |
| `primaria` sobre `superficie` (escuro) | 8,00:1 | AAA |
| `critico` sobre `superficie` (escuro) | 7,23:1 | AAA |
| `borda` sobre `fundo` (escuro) | 3,71:1 | AA para componentes |
| `borda` sobre `superficie` (escuro) | 3,33:1 | AA para componentes |
| `sobre-primaria` sobre `primaria-hover` (escuro) | 11,04:1 | AAA |
| `#121417` sobre `critico-hover` (escuro) | 9,88:1 | AAA |
| `texto-secundario` sobre `fundo` (escuro) | 7,44:1 | AAA |
| `sobre-primaria` sobre `primaria` (escuro) | 8,91:1 | AAA |
| `em-breve` sobre `fundo` (escuro) | 8,85:1 | AAA |
| `critico` sobre `fundo` (escuro) | 8,06:1 | AAA |

Regra prática: o âmbar `em-breve` nunca é cor de texto no modo claro. `divisoria` nunca é a única borda de um campo ou controle: para isso existe `borda`. Ele aparece como fundo, sempre com `texto` por cima, ou como indicador acompanhado de um rótulo de texto. Um estado nunca depende só da cor: "atrasado" e "em breve" têm sempre um rótulo ou um ícone.

## 3. Tipografia

| Papel | Família | Pesos | Uso |
| :---- | :------ | :---- | :-- |
| Display | Bricolage Grotesque | 600 | Títulos de página, horários em destaque, números do calendário |
| Texto | Figtree | 400 e 600 | Todo o restante: listas, formulários, botões |

Fallbacks: `system-ui, sans-serif` para as duas. Origem das fontes: arquivos `woff2` auto-hospedados em `static/fonts/` (licença SIL Open Font License), com `font-display: swap`. São só três arquivos (Bricolage 600, Figtree 400 e 600), para a página carregar rápido em conexão móvel; outro peso só entra se uma tela realmente precisar. Bricolage Grotesque tem números marcantes, que ajudam a ler horários de relance. Figtree tem boa leitura em telas pequenas e acentuação completa do português.

### 3.1 Escala tipográfica

| Token | Tamanho / entrelinha | Peso | Família | Uso |
| :---- | :------------------- | :--- | :------ | :-- |
| `xs` | 12 px / 16 px | 600 | Figtree | Selos ("em breve", "atrasada") |
| `sm` | 14 px / 20 px | 400 ou 600 | Figtree | Metadados, rótulos de campo (600), mensagens de erro |
| `base` | 16 px / 24 px | 400 | Figtree | Texto, títulos de tarefa, campos e botões |
| `lg` | 18 px / 26 px | 600 | Figtree | Títulos de cartão e de modal |
| `xl` | 22 px / 28 px | 600 | Bricolage Grotesque | Títulos de seção, horários em destaque |
| `2xl` | 28 px / 34 px | 600 | Bricolage Grotesque | `h1` de cada página |

Regras:

1. Os horários usam algarismos tabulares (`font-variant-numeric: tabular-nums`) para que as listas fiquem alinhadas.
2. O texto de corpo e o dos campos nunca ficam abaixo de 16 px (`base`), para evitar o zoom automático do iOS nos campos. `xs` e `sm` são só para textos auxiliares.
3. Não há outros tamanhos além da escala. Poucos degraus mantêm a hierarquia calma.

## 4. Espaçamento, grade e forma

- **Espaçamento:** a escala padrão do Tailwind CSS v4 (múltiplos de 4 px: `p-1` = 4 px, `p-2` = 8 px, `p-4` = 16 px…). Não há tokens próprios de espaçamento.
- **Contêiner:** o conteúdo principal tem no máximo 720 px de largura, centralizado, com 16 px de margem lateral no celular. Listas de tarefas em linhas muito largas são difíceis de ler.
- **Raios:** 6 px nas caixas de seleção, 8 px em campos e botões, 12 px em cartões e modais, e selos totalmente arredondados.
- **Sombras:** nenhuma em cartões; a separação vem da cor `superficie` sobre o `fundo`. Só os modais no modo claro têm sombra: `0 8px 24px` na cor `texto` a 12 % de opacidade. No modo escuro não há sombras, porque elas quase não aparecem sobre fundos escuros.

- Alvos de toque de no mínimo 44 × 44 px, inclusive as caixas de seleção de concluir tarefa.
- Layout mobile first a partir de 360 px, em três faixas, com os breakpoints padrão do Tailwind:

| Faixa | Largura | Navegação | Botão de criar | Conteúdo |
| :---- | :------ | :-------- | :------------- | :------- |
| Celular | até 767 px | Barra inferior fixa | Redondo e flutuante | Uma coluna, margem lateral de 16 px |
| Tablet (`md`) | 768 a 1023 px | Barra inferior fixa, como no celular | Redondo e flutuante | Uma coluna centralizada, no máximo 720 px |
| PC (`lg`) | a partir de 1024 px | Barra lateral à esquerda | "Nova tarefa" no topo da barra lateral | No máximo 720 px; o calendário pode ocupar a largura disponível |

- Toda tela é verificada nas três faixas: 360 px (celular), 768 px (tablet) e 1280 px (PC), nos modos claro e escuro.

## 5. Componentes

| Componente | Descrição e regras |
| :--------- | :----------------- |
| Item de tarefa | Caixa de concluir à esquerda (alvo de 44 px), título, metadados em `texto-secundario` (horário, lista, recorrência). Se vence em breve, leva uma barra lateral `em-breve` e o rótulo "em breve". Se está atrasado, leva o rótulo "atrasada" em `critico`. |
| Navegação | No celular e no tablet, barra inferior fixa com quatro itens: Hoje, Calendário, Listas e Perfil, cada um com ícone e rótulo de texto (nunca só ícone). A partir de 1024 px, os mesmos itens em uma barra lateral à esquerda. O item ativo usa `primaria` e `aria-current="page"` |
| Botão de criar | No celular e no tablet, botão redondo de 56 px na cor `primaria`, com o ícone `plus` e `aria-label="Nova tarefa"`, fixo no canto inferior direito, acima da barra de navegação. A partir de 1024 px, vira o botão principal "Nova tarefa" no topo da barra lateral |
| Campos de formulário | Rótulo visível sempre acima do campo, nunca só *placeholder*. O erro aparece abaixo, em `critico`, ligado por `aria-describedby` |
| Avisos na tela (toasts) | Anunciados com `role="status"`. No celular e no tablet aparecem na base da tela, acima da barra de navegação; a partir de 1024 px, no canto inferior direito. Ficam 5 segundos; os que oferecem "Desfazer" (ao concluir ou excluir uma tarefa) ficam 8 segundos. Todos pausam enquanto recebem o mouse ou o foco, para que ninguém perca a ação por falta de tempo |

### 5.1 Botões

| Variante | Fundo | Texto | Hover |
| :------- | :---- | :---- | :---- |
| Principal | `primaria` | `sobre-primaria` | Fundo `primaria-hover` |
| Secundário | transparente com borda `borda` | `primaria` | Fundo `superficie` e borda `primaria`; o texto não muda |
| Destrutivo | `critico` | branco (claro) ou `#121417` (escuro) | Fundo `critico-hover` |

Todos: altura mínima de 44 px, texto com verbo de ação ("Salvar tarefa", não "OK") e foco visível com contorno de pelo menos 2 px na cor `primaria` (WCAG 2.2, critério 2.4.13), afastado do botão para não se confundir com a borda.

## 6. Iconografia

SVG em linha, com `currentColor` para herdar a cor do texto. Biblioteca: [Lucide](https://lucide.dev) (licença ISC), com o traço padrão de 2 px. Só os ícones usados são copiados para `templates/icones/<nome>.svg` e incluídos com `{% include %}`: não há pacote nem CDN de ícones. O aviso de licença do Lucide fica junto, em `templates/icones/LICENSE`.

| Uso | Ícone |
| :-- | :---- |
| Concluir | `check` |
| Adiar (soneca) | `alarm-clock` |
| Recorrência | `repeat` |
| Aviso | `bell` |
| Calendário | `calendar` |
| Atrasada | `circle-alert` |

Ícones decorativos com `aria-hidden="true"`. Os que funcionam sozinhos como botão levam `aria-label` no elemento interativo.

## 7. Imagens

1. O MVP não tem fotografias de conteúdo.
2. **Logo:** um marcador de página (a fita que se deixa no livro para lembrar onde parou) seguido do nome "Mneo" em Bricolage Grotesque 600. O marcador é um retângulo em pé com a ponta inferior recortada em dois "V", formando um "M" discreto, e uma faixa horizontal âmbar (`em-breve`) perto do topo, que marca o que vem a seguir. No modo claro, o marcador usa `primaria` e o nome usa `texto`; no modo escuro, `primaria` (`#5FC4C0`) e `texto` do modo escuro. A geometria de referência, em uma caixa de 40 × 56: contorno `M4 4 H36 V52 L28 44 L20 52 L12 44 L4 52 Z` e faixa em `x=4 y=12`, com 32 × 7. Nos arquivos finais, o nome vira contorno (sem depender da fonte instalada).
3. **Ícone do app e favicon:** o marcador em branco com a faixa âmbar, centralizado sobre um quadrado `#0E5E63` de cantos arredondados (raio de cerca de 23 % do lado). Geometria de referência em 96 × 96: fundo `rx=22`, marcador `M30 18 H66 V78 L57 69 L48 78 L39 69 L30 78 Z`, faixa em `x=30 y=28`, com 36 × 8. Arquivos: `favicon.svg`, PNG de 192 e 512 px e uma versão *maskable* com o marcador dentro da zona segura central (80 % do lado).
4. Ícones do PWA em PNG nos tamanhos exigidos pelo manifesto (192 e 512 px, mais a versão *maskable*).
5. Toda imagem tem texto alternativo descritivo em português (passando pelo sistema de tradução) e dimensões explícitas.

## 8. Movimento

- Permitido: transições de cor, fundo, borda e opacidade de 150 ms com `ease-out` em *hover* e foco; esmaecimento (opacidade) de 200 ms quando uma tarefa é concluída.
- Não se usa: animações em laço, efeitos de paralaxe, nem movimento que atrase uma ação do usuário.
- Com `prefers-reduced-motion: reduce`, as transições são removidas e a mudança de estado acontece sem animação.

## 9. Implementação dos tokens

Os tokens vivem no bloco `@theme` de `static/src/app.css` (Tailwind CSS v4), com os nomes da seção 2 (`--color-fundo`, `--color-primaria`, `--color-em-breve`…) e as famílias da seção 3 (`--font-display`, `--font-texto`). O modo escuro redefine as mesmas variáveis em `@media (prefers-color-scheme: dark)` e em `[data-tema="escuro"]`, de modo que as classes (`bg-fundo`, `text-primaria`) não mudam entre os modos. Nenhum template usa hex ou valores arbitrários fora desses tokens.

## 10. Voz e textos

- Português do Brasil, tratando o usuário por você, com frases curtas. Primeiro a ação, depois a explicação.
- Tom calmo e direto, sem culpa: "Ficou para depois. Quer escolher outro horário?" em vez de "Você esqueceu!". Sem pontos de exclamação nos avisos comuns.
- Horários e datas no padrão brasileiro: "seg., 14 de dez., 09:00", "hoje às 18:30", "amanhã".
- Todo texto passa pelo sistema de tradução do Django, porque o produto será traduzido para espanhol e inglês.
