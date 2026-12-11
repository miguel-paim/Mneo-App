---
description: Audita uma épica antes de fechá-la, verificando se o que foi marcado como cumprido realmente está cumprido
argument-hint: "XX"
---

Audite a épica $ARGUMENTS (se não for indicada, a da iteração ativa em `registro-pendencias.md`). O fluxo completo está na seção 4.6 de `_planejamento/README.md`: siga-o exatamente como está escrito lá.

Convém executar este comando em uma sessão nova, sem o contexto de quem construiu a épica: assim a revisão não se apoia no que o agente já acredita ter feito.

1. **Leia** o `AGENTS.md`, o `DESIGN.md` se existir, a definição da épica, cada iteração com seus critérios, todos os seus diários, os RDA relacionados, as especificações e o contrato da API se houver, e `00_produto/auditoria-tecnica.md` para saber o último número de auditoria e os achados abertos.
2. **Verifique com medições reais**, não com o que dizem os diários: execute os comandos de verificação do `AGENTS.md`, percorra o código que cada iteração tocou e compare cada critério marcado como cumprido com o que realmente existe.
3. **Revise como um desenvolvedor sênior especialista no stack** do projeto: «Padrões de qualidade» do `AGENTS.md`, dívida técnica declarada ou escondida, e conformidade com o `DESIGN.md` e o `AGENTS.md`.
4. **Revise os documentos:** procure nas zonas de documentação arquivos `.md` que não estejam em `.claude/hooks/documentos-permitidos.md` e relate-os como achado; não os apague.
5. **Escreva a auditoria** em `00_produto/auditorias/auditoria-NN.md` com o modelo `_planejamento/modelos/auditoria.md` (NN = último número usado mais um) e adicione os achados ao índice de `auditoria-tecnica.md`.
6. **Não corrija nada** durante a auditoria. Os achados Altos e Médios entram no backlog, e o desenvolvedor decide o que é corrigido antes do fechamento.
