# Épica 05 · Avisos

- **Estado:** Pendente
- **Objetivo:** cada tarefa com horário gera um aviso que chega no máximo 1 minuto depois do horário programado, por Web Push ou e-mail, mesmo com o app fechado.

## Escopo

1. Model de aviso e comando `enviar_avisos`, idempotente, para a tarefa agendada do Alwaysdata.
2. Envio por e-mail.
3. PWA instalável (manifesto e *service worker*).
4. Inscrição e envio de Web Push.
5. Antecedência automática por categoria.

## Fora do escopo

- WhatsApp, modo insistente e resumo da manhã (backlog pós-MVP).

## Iterações

| Iteração | Nome |
| :------- | :--- |
| 05-01 | Model de aviso e comando `enviar_avisos` |
| 05-02 | Aviso por e-mail |
| 05-03 | PWA instalável |
| 05-04 | Web Push |
| 05-05 | Antecedência por categoria |

## Decisões da épica

- Web Push enviado com `pywebpush` e chaves VAPID em variáveis de ambiente (atualização no RDA-007).

## Critério de conclusão

- Em produção, avisos de teste chegam em Android e em iPhone (com o app instalado) no máximo 1 minuto depois do horário, medido pelo registro de envios.
- Rodar `enviar_avisos` duas vezes seguidas não gera envio duplicado (teste automatizado).

## Fechamento

- **Diário de fechamento:** —
