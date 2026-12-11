---
description: Fecha a épica atual e propõe, revisadas por um especialista no stack, as iterações da próxima
argument-hint: "[número da épica que fecha, opcional]"
---

Feche a épica $ARGUMENTS (se não for indicada, a da iteração ativa em `registro-pendencias.md`) e planeje a próxima. O fluxo completo está na seção 4.4 de `_planejamento/README.md`: siga-o exatamente como está escrito lá. Este comando acrescenta só o que vem a seguir.

## 1. Leia antes de propor

1. O `AGENTS.md` completo, em especial «Stack e versões» e «Padrões de qualidade».
2. O `README.md` (raiz) e, se o projeto tem interface, o `DESIGN.md`.
3. `_planejamento/README.md`, `00_produto/registro-pendencias.md` (backlog) e `00_produto/decisoes.md`.
4. A definição da épica que fecha, suas iterações e seus diários.
5. A definição da próxima épica, as especificações relacionadas e, se existir, o contrato `docs/api/openapi.yaml`.

Se a épica ainda tem iterações não concluídas, diga isso e não a feche.

## 2. Feche a épica

Escreva o diário de fechamento na pasta `diarios/` da épica com o modelo `_planejamento/modelos/diario-fechamento.md`: critério de conclusão verificado com evidência, achados abertos, decisões do desenvolvedor e revisão no fechamento. Aplique no registro, na mesma passada, o que a revisão mudar.

## 3. Revise como especialista antes de propor

Assuma o papel de **desenvolvedor sênior especialista no stack declarado no `AGENTS.md`** (por exemplo, especialista em Java e Spring Boot, em Python e Django ou em Astro, conforme o projeto). Antes de apresentar as iterações, revise cada uma contra os «Padrões de qualidade» do `AGENTS.md`:

- Separação de responsabilidades e padrões de projeto adequados ao problema.
- Testes que correspondem à mudança e verificação mensurável nos critérios.
- Segurança: validação de entradas, tratamento de segredos, permissões.
- Dívida técnica que a épica que fecha carrega (diários, achados abertos).
- **Superengenharia:** um padrão, uma camada ou uma dependência só são propostos se resolvem um problema real do projeto, na proporção do nível dele. Se algo sobra, tire.

Se uma iteração precisa de ajustes para cumprir os padrões, ajuste-a antes de propor.

## 4. Proponha e espere a aprovação

Apresente no chat as iterações da próxima épica (número, nome, objetivo em uma linha, itens do backlog que cobre e o que cada uma precisa), todas dentro do tamanho máximo, e adicione uma seção **«Revisão técnica do especialista»** com o que você ajustou e por quê. Não gere nenhum arquivo de iteração até o desenvolvedor aprovar.

Com a aprovação, siga os passos de geração e preparação da seção 4.4 de `_planejamento/README.md`.
