# Épica 02 · Design e contas

- **Estado:** Pendente
- **Objetivo:** o usuário cria uma conta, confirma o e-mail, entra, sai, recupera a senha e ajusta o fuso horário, em telas que já seguem o sistema de design.

## Escopo

1. Tokens do `DESIGN.md` no `@theme` do Tailwind e componentes base (botões, campos, mensagens).
2. Layout responsivo e navegação.
3. Cadastro, confirmação de e-mail, login e logout.
4. Recuperação de senha.
5. Perfil com nome e fuso horário.

## Fora do escopo

- Login com Google (proposta fora do escopo).
- Exclusão e exportação da conta (Épica 06).

## Iterações

| Iteração | Nome |
| :------- | :--- |
| 02-01 | Tokens do sistema de design e componentes base |
| 02-02 | Layout responsivo e navegação |
| 02-03 | Cadastro e confirmação de e-mail |
| 02-04 | Login, logout e recuperação de senha |
| 02-05 | Perfil e fuso horário |

## Decisões da épica

- E-mails enviados pelo SMTP do Alwaysdata (RDA-012).
- O sistema de design está completo no `DESIGN.md`, incluindo logo e favicon.
- Remetente `Mneo <nao-responda@mneo-app.alwaysdata.net>`. Contato para dúvidas: `suporte@mneo-app.alwaysdata.net`.

## Critério de conclusão

- Todos os critérios de `spec-contas-de-usuario.md` verificados, e a especificação em `Vigente`.
- Telas de contas sem erros de contraste ou de rótulo em uma verificação com axe ou Lighthouse, em 360 px, 768 px e 1280 px.

## Fechamento

- **Diário de fechamento:** —
