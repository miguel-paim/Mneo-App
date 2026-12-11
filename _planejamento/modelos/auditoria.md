# Auditoria NN · Título

| Metadado | Valor |
| :------- | :---- |
| Data | AAAA-MM-DD |
| Auditor | ferramenta e modelo, ou pessoa |
| Commit auditado | hash e branch |
| Escopo | o que foi auditado: uma épica, suas iterações e commits, ou os insumos iniciais |
| Método | o que foi lido e o que foi executado de verdade (comandos, medições) |
| Limitações | o que não foi possível revisar e por quê |

> Salve como `00_produto/auditorias/auditoria-NN.md`, onde NN é o último número do índice de `auditoria-tecnica.md` mais um. Os achados novos também são adicionados à tabela desse índice, que é onde o estado deles é atualizado. Esta auditoria não é editada depois de entregue.

## 1. Veredito

Três a cinco linhas: se o que foi auditado cumpre o que diz cumprir e qual é a coisa mais importante que você encontrou.

## 2. O que foi bem implementado

- …

## 3. Verificações técnicas

| Verificação | Comando ou medição | Resultado |
| :---------- | :----------------- | :-------- |
| … | … | … |

## 4. Rastreabilidade do plano à implementação

> Para a auditoria de uma épica: cada critério marcado como cumprido, comparado com o que realmente existe. Se a auditoria é de insumos iniciais, apague a seção.

| Iteração | Critério | Marcado | Verificado | Observação |
| :------- | :------- | :------ | :--------- | :--------- |
| XX-YY | … | Sim | Sim / Não | … |

## 5. Conformidade com DESIGN.md e AGENTS.md

- Padrões de qualidade, regras técnicas e de design: o que é cumprido e o que não é, com exemplos concretos.
- Documentos fora de `.claude/hooks/documentos-permitidos.md`: quais existem, ou «nenhum».

## 6. Achados

| ID | Severidade | Área | Achado | Onde | Ação recomendada |
| :- | :--------- | :--- | :----- | :--- | :--------------- |
| AUD-NN-001 | Alta / Média / Baixa | … | … | arquivo ou pasta | … |

## 7. Fechamento de achados anteriores

> Achados abertos de auditorias anteriores que esta revisão verificou como resolvidos, com a evidência. Se não houver, escreva «Nenhum».

- AUD-NN-MMM: resolvido em XX-YY (medido em …).
