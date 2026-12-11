# Épica 06 · Lançamento do MVP

- **Estado:** Pendente
- **Objetivo:** o MVP está seguro, cumpre a LGPD e está publicado para usuários reais.

## Escopo

1. Segurança de produção: cabeçalhos, cookies seguros, limite de tentativas de login.
2. LGPD: política de privacidade, termos de uso, exportação e exclusão da conta.
3. Auditoria final do MVP.
4. Lançamento.

## Fora do escopo

- Funcionalidades pós-MVP do backlog.

## Iterações

| Iteração | Nome |
| :------- | :--- |
| 06-01 | Segurança de produção |
| 06-02 | Política de privacidade e termos |
| 06-03 | Exportação e exclusão da conta |
| 06-04 | Auditoria final e lançamento |

## Decisões da épica

- Na 06-02 o agente redige um rascunho da política de privacidade e dos termos de uso com base no que o app realmente coleta (conta, tarefas, inscrições de push), nos fornecedores (Alwaysdata) e no contato `suporte@mneo-app.alwaysdata.net`. O rascunho é revisado e aprovado pelo desenvolvedor, de preferência com um advogado, antes de ir ao ar; a iteração só termina com essa aprovação registrada no diário.

## Critério de conclusão

- `manage.py check --deploy` sem avisos em produção.
- Nenhum achado Alto ou Médio aberto na auditoria final.
- Exclusão de conta remove os dados pessoais do usuário, verificado por teste automatizado.

## Fechamento

- **Diário de fechamento:** —
