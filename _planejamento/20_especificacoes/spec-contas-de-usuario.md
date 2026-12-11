# Especificação · Contas de usuário

- **Estado:** Rascunho
- **Última revisão:** 2026-12-10
- **Iterações:** 02-03, 02-04, 02-05

## Problema ou necessidade

Cada pessoa precisa de um espaço só seu, protegido por senha, para guardar tarefas e receber avisos no horário certo do lugar onde mora. Sem conta não há avisos, porque eles são enviados para um e-mail ou aparelho de uma pessoa identificada.

## Comportamento esperado

Quem chega ao app cria uma conta com e-mail e senha e recebe um e-mail para confirmar o endereço. Só depois de clicar no link consegue entrar; se o e-mail não chegar, pode pedir outro. Se esquecer a senha, pede um link de redefinição por e-mail. No perfil, ajusta o nome e o fuso horário, que decide em que horário as tarefas aparecem e os avisos chegam. Tudo funciona no celular e sem JavaScript.

## Requisitos funcionais

1. Cadastro com e-mail, senha e confirmação da senha.
2. Envio de um e-mail de confirmação com link de uso único, e opção de reenviar o link a partir da tela de login.
3. Login com e-mail e senha, só para contas com e-mail confirmado, e logout.
4. Recuperação de senha por e-mail, com link de uso único e validade limitada.
5. Perfil com nome e fuso horário editáveis. O e-mail é exibido, mas não muda nesta versão.
6. Todas as páginas do app, menos cadastro, login, recuperação de senha, confirmação de e-mail e páginas públicas, exigem login.

## Regras de negócio

1. O e-mail é único sem diferenciar maiúsculas de minúsculas: `Ana@Exemplo.com` e `ana@exemplo.com` são a mesma conta.
2. A senha segue os validadores padrão do Django (tamanho mínimo, não parecida com o e-mail, não comum, não só números).
3. O link de confirmação e o de redefinição de senha valem uma única vez. O de redefinição expira no prazo padrão do Django (`PASSWORD_RESET_TIMEOUT`, 3 dias), salvo decisão em contrário.
4. A recuperação de senha responde da mesma forma se o e-mail existir ou não, para não revelar quem tem conta.
5. O login com credenciais erradas mostra uma única mensagem genérica, sem dizer se o erro foi no e-mail ou na senha.
6. O fuso horário padrão de uma conta nova é `America/Sao_Paulo`. Só são aceitos nomes IANA válidos.
7. A confirmação de e-mail é obrigatória antes do primeiro uso: uma conta não confirmada não consegue entrar. O link de confirmação expira no mesmo prazo do link de redefinição de senha.
8. O reenvio do link de confirmação é limitado a um por minuto por conta, e responde da mesma forma se o e-mail existir ou não.

## Cenários

- **Dado** um visitante, **quando** se cadastra com um e-mail novo e uma senha válida, **então** a conta é criada, um e-mail de confirmação é enviado e ele vê uma mensagem pedindo para confirmar.
- **Dado** que já existe a conta `ana@exemplo.com`, **quando** alguém tenta se cadastrar com `ANA@exemplo.com`, **então** o cadastro é recusado com a mensagem de que o e-mail já está em uso.
- **Dado** uma conta ainda não confirmada, **quando** a pessoa tenta entrar com a senha correta, **então** continua deslogada e vê uma mensagem pedindo para confirmar o e-mail, com a opção de reenviar o link.
- **Dado** um usuário com a senha errada, **quando** tenta entrar, **então** vê "E-mail ou senha incorretos." e continua deslogado.
- **Dado** um e-mail que não tem conta, **quando** alguém pede a recuperação de senha, **então** vê a mesma mensagem de quando o e-mail existe, e nenhum e-mail é enviado.
- **Dado** um link de redefinição já usado, **quando** é aberto de novo, **então** a página informa que o link não é mais válido e oferece pedir outro.
- **Dado** um usuário logado, **quando** muda o fuso horário para `America/Manaus`, **então** o perfil salva o novo fuso e os horários passam a ser exibidos nele.
- **Dado** um visitante deslogado, **quando** acessa uma página do app, **então** é levado ao login e, depois de entrar, volta para a página que tentou abrir.

## Critérios de aceitação

- **CA-01:** o cadastro com e-mail novo e senha válida cria o usuário e envia exatamente um e-mail de confirmação (teste com o backend de e-mail em memória).
- **CA-02:** o cadastro com um e-mail existente, com outra combinação de maiúsculas, é recusado (teste automatizado).
- **CA-03:** o link de confirmação marca o e-mail como confirmado e não funciona uma segunda vez (teste automatizado).
- **CA-04:** login com credenciais corretas cria a sessão; com credenciais erradas, responde com a mensagem genérica e sem sessão (teste automatizado).
- **CA-05:** a recuperação de senha responde igual para e-mail existente e inexistente, e só envia e-mail no primeiro caso (teste automatizado).
- **CA-06:** o link de redefinição permite trocar a senha uma única vez (teste automatizado).
- **CA-07:** o perfil aceita um fuso IANA válido e recusa um inválido (teste automatizado).
- **CA-08:** toda página do app redireciona um visitante deslogado para o login com o parâmetro `next` (teste automatizado sobre a lista de rotas protegidas).
- **CA-09:** os formulários de cadastro, login, recuperação e perfil funcionam com o JavaScript desligado e têm rótulos visíveis ligados aos campos (verificação manual e axe).
- **CA-10:** uma conta não confirmada não cria sessão no login, mesmo com a senha correta, e o reenvio do link envia um novo e-mail no máximo uma vez por minuto (teste automatizado).

## Restrições técnicas

- Usar as views e os formulários de autenticação do Django (`LoginView`, `PasswordResetView` e afins) sempre que servirem, em vez de reescrevê-los.
- Os textos dos e-mails e das páginas passam pelo sistema de tradução.
- Os logs não registram e-mails nem senhas, só o ID do usuário.

## Fora do escopo

- Login com Google ou outro login social.
- Troca de e-mail, exclusão e exportação da conta (exclusão e exportação na Épica 06).
- Autenticação em dois fatores.

## Perguntas abertas

- Nenhuma. Os e-mails saem de `Mneo <nao-responda@mneo-app.alwaysdata.net>` pelo SMTP do Alwaysdata e indicam `suporte@mneo-app.alwaysdata.net` no rodapé (RDA-012).
