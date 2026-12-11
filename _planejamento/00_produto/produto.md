# Produto · Mneo

- **Cliente:** projeto próprio. O desenvolvedor é também o dono do produto.
- **Desenvolvedor:** Miguel Paim · <https://github.com/miguel-paim>
- **Documento base:** descrição do projeto «Sistema de Lembretes, Tarefas e Produtividade Inteligente», entregue pelo desenvolvedor no planejamento inicial.
- **Última revisão:** 2026-12-10

---

## 1. Propósito

Fazer a pessoa lembrar do que importa na hora certa, sem precisar de vários apps e sem ser soterrada por notificações. Em uma frase: **abrir o Mneo e saber em segundos o que vem a seguir, e confiar que o aviso vai chegar.**

## 2. O que é

1. Um app web (PWA instalável no celular) de tarefas, agenda e avisos, em português do Brasil.
2. Na primeira versão publicável (MVP): contas com e-mail e senha; tarefas com subtarefas, prioridades e listas; data, hora e recorrência flexível ("toda 2ª terça"); soneca; calendário; avisos por Web Push e e-mail, com antecedência por categoria.
3. Depois do MVP, por ordem de prioridade do backlog: checklists reutilizáveis, bloco de notas, grade semanal, linguagem natural, modo insistente, resumo da manhã, WhatsApp, "Não Posso Esquecer", captura por voz, hábitos e Pomodoro, listas compartilhadas, "Cobrar Alguém", tradução para espanhol e inglês.

## 3. O que não é

1. Não é um app nativo de Android ou iOS. Tudo roda no navegador e como PWA. Por isso, **alertas por localização em segundo plano e widgets na tela inicial não são possíveis na web**: ficam no backlog como itens a investigar, sem compromisso.
2. Não é uma ferramenta de gestão de projetos (quadros kanban, diagramas de Gantt, controle de horas).
3. Não é um calendário que sincroniza com Google Agenda ou Outlook no MVP.
4. Não tem API pública nem integrações de terceiros no MVP.
5. Não é pago no MVP. Planos e cobrança não estão no escopo.

O que não está no backlog nem em uma iteração está fora do escopo. Uma ideia nova entra em «Propostas fora do escopo» do registro, e o desenvolvedor decide.

## 4. Público-alvo

| Perfil | Situação | O que precisa do produto |
| :----- | :------- | :----------------------- |
| Pessoa com rotina cheia (trabalho, casa, contas a pagar) | Celular na mão, com pressa, entre uma coisa e outra | Criar um lembrete em poucos toques e receber o aviso na hora certa |
| Pessoa que esquece compromissos recorrentes | Contas mensais, remédios, coisas que se repetem | Recorrência que entende regras reais ("todo dia 10", "toda 2ª terça") e não falha |
| Pessoa que ignora notificações demais | Recebe dezenas de alertas por dia | Poucos avisos, pontuais e que possam ser adiados sem culpa |

Condições de uso a considerar em todo o design:

- Uso principalmente no celular, com uma mão e pouco tempo, mas também no tablet e no PC. Telas a partir de 360 px.
- Conexão móvel instável: as páginas precisam ser leves e os formulários funcionarem sem JavaScript.
- No iPhone, o Web Push só funciona com o app instalado na tela inicial (iOS 16.4 ou superior). O app precisa explicar isso na hora de ativar os avisos.

## 5. Idioma e tom

- Todo o produto está em **português do Brasil**: ortografia, vocabulário e formatos do Brasil (datas `10/12/2026`, horas `09:00`, moeda `R$ 1.234,56`, semana começando no domingo no calendário, salvo decisão em contrário).
- Tratamento por **você**, frases curtas e diretas, sem tecnicismos desnecessários. Tom calmo e sem culpa (ver `DESIGN.md`, seção 10).
- Todo texto visível passa pelo sistema de tradução do Django, porque o produto será traduzido para espanhol e inglês.

## 6. Indicadores de sucesso

1. **Pontualidade dos avisos:** um aviso é enviado no máximo 1 minuto depois do horário programado. Medido pelo registro de envios (diferença entre horário programado e horário de envio).
2. **Adoção e uso:** usuários ativos por semana, isto é, contas que concluíram ao menos uma tarefa nos últimos 7 dias, contadas no próprio banco, sem ferramenta de analytics externa. Por enquanto não há meta; o número é acompanhado a partir do lançamento.

## 7. Marcos

| Data | Marco | Referência |
| :--- | :---- | :--------- |
| Sem data fixa | MVP publicado (épicas 01 a 06) | `registro-pendencias.md` |

Não há prazo comprometido: o MVP é publicado quando as épicas 01 a 06 estiverem concluídas.
