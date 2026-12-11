# Épica 04 · Agenda e recorrência

- **Estado:** Pendente
- **Objetivo:** as tarefas ganham data e hora no fuso do usuário, se repetem com regras reais ("toda 2ª terça", "todo dia 10"), podem ser adiadas e aparecem em um calendário.

## Escopo

1. Data e hora de vencimento, salvas em UTC e exibidas no fuso do perfil.
2. Regras de recorrência e geração da próxima ocorrência ao concluir.
3. Soneca e adiamento.
4. Calendário (mês e semana).

## Fora do escopo

- Envio de avisos (Épica 05).
- Linguagem natural (backlog pós-MVP).

## Iterações

| Iteração | Nome |
| :------- | :--- |
| 04-01 | Data e hora de vencimento |
| 04-02 | Regras de recorrência |
| 04-03 | Conclusão de tarefas recorrentes |
| 04-04 | Soneca e adiamento |
| 04-05 | Calendário |

## Decisões da épica

- Recorrência calculada com `python-dateutil` (`rrule`), regra guardada como texto RRULE (RDA-014).

## Critério de conclusão

- Testes de recorrência cobrindo mudanças de mês, anos bissextos, "5ª semana" inexistente e o fuso de São Paulo, todos passando.
- Especificação da agenda em `Vigente`.

## Fechamento

- **Diário de fechamento:** —
