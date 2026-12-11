---
description: Executa uma iteração completa seguindo o AGENTS.md, com verificação medida, diário e registro em dia
argument-hint: "XX-YY"
---

Execute a iteração $ARGUMENTS. Se o número não for indicado, use a iteração ativa de `_planejamento/00_produto/registro-pendencias.md`. O fluxo completo está na seção «Fluxo de trabalho por iteração» do `AGENTS.md` e na seção 4.1 de `_planejamento/README.md`: siga-o exatamente como está escrito lá. Este comando é um lembrete dos passos que não podem ser pulados.

1. **Leia** na ordem do `AGENTS.md` («Ordem de leitura obrigatória»): o registro, o arquivo da iteração, a especificação dela e o contrato da API se houver, os RDA relacionados e os diários anteriores da mesma épica.
2. **Confira a definição de pronta** do `AGENTS.md`. Se algo falhar, não comece: diga o que falta e proponha como resolver.
3. **Marque a iteração como `Em andamento`** no registro e, se o projeto trabalha com branches, proponha o nome da branch e espere a aprovação.
4. **Implemente** só o que está nos critérios de aceitação, aplicando os «Padrões de qualidade» do `AGENTS.md` como faria um desenvolvedor sênior especialista no stack do projeto, sem superengenharia. O que estiver fora do escopo vai como proposta para o registro.
5. **Verifique** segundo a definição de concluído: cada critério que você marcar leva o comando ou a medição e o resultado. Se um dado só pode ser obtido pelo desenvolvedor e você já tentou por todos os meios, preencha a seção «Evidência do desenvolvedor» da iteração.
6. **Escreva o diário** na pasta `diarios/` da épica com `_planejamento/modelos/diario.md`, incluindo a revisão. Não crie nenhum outro arquivo `.md` (seção «Documentos permitidos» do `AGENTS.md`).
7. **Atualize o registro** na mesma passada: estado da iteração, linhas do backlog que ela cobriu e uma linha de histórico com link para o diário.
8. **Deixe a iteração `Em revisão`** e entregue o resumo com os arquivos modificados e o commit sugerido, com o formato e o tamanho do `AGENTS.md`.
9. Se era a **última iteração da épica**, siga com o fechamento e a proposta da próxima (`/proxima-epica`).
