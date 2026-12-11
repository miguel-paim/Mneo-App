# Iteração XX-YY · Nome

- **Épica:** XX · Nome
- **Estado:** Pendente
- **Branch sugerida:** iteracao/XX-YY-descricao-curta
- **Depende de:** XX-YY ou —
- **Especificação:** spec-funcionalidade.md (CA-01, CA-02) ou —
- **RDA relacionados:** RDA-XXX ou —
- **Achados que fecha:** AUD-NN-MMM ou —
- **Mudança de esquema:** não | sim: quais tabelas ou campos, e se dá para reverter
- **Backup antes do deploy:** não se aplica | o que é salvo e onde, antes do deploy

> As duas últimas linhas só entram em um projeto com banco de dados em produção; se não for o caso, apague-as. Com branch única `main`, a linha de branch diz «Branch: main».

## Objetivo

Uma ou duas frases: o que a iteração deixa funcionando.

## Ponto de partida

> Opcional, em um projeto com código existente: o que existe hoje no código e que a iteração deve verificar lendo os arquivos antes de escrever. Se não se aplica, apague a seção.

- …

## Escopo e entregas

- …

## Conteúdo aprovado (copiar exatamente)

> Opcional, quando a iteração publica textos, dados ou imagens aprovados pelo cliente ou pelo desenvolvedor: são copiados literalmente, sem reescrever. Se não se aplica, apague a seção.

- …

## Decisões do desenvolvedor

> Opcional: decisões já tomadas que condicionam como se implementa (com a data). Se não houver, apague a seção.

- …

## Plano técnico

> Entra se a iteração toca arquitetura, dados, API ou integrações (a partir do nível médio) e sempre no nível complexo; se não, apague a seção.

Componentes tocados, mudanças no modelo de dados ou no contrato, decisões de implementação, padrões de qualidade do `AGENTS.md` que se aplicam (padrões de projeto, testes, segurança) e riscos.

## Tarefas

1. …

## Tarefas do desenvolvedor

> Opcional: o que só o desenvolvedor pode fazer (configurar um serviço externo, testar em um celular, entregar um acesso), planejado desde o início. Se não houver, apague a seção.

1. …

## Critérios de aceitação

- [ ] CA-01 da especificação (é citado, não copiado)
- [ ] … (critério técnico próprio, verificável com uma medição ou um comando)

## Riscos

> Opcional: o que pode dar errado e como é detectado ou mitigado. Se não houver riscos relevantes, apague a seção.

- …

## Deploy

> Opcional, se a iteração é publicada em produção: passos, verificação depois de publicar e como reverter. Se não se aplica, apague a seção.

- …

## Fora do escopo

- …

## Dados necessários

### Do negócio

- … ou «Nenhum»

### Do desenvolvedor

- … ou «Nenhum»

## Evidência do desenvolvedor

> Só se o agente, depois de tentar por todos os meios, não conseguiu obter um dado que um critério exige (um painel de um serviço externo, uma medição em um dispositivo real). O agente adiciona esta seção durante a iteração e o desenvolvedor responde. Se não for necessária, apague a seção.

- **Data e hora dos testes:** AAAA-MM-DD HH:MM
- **Commit implantado:** hash curto ou —

### O que o agente tentou

| Dado | O que tentou | Por que não conseguiu |
| :--- | :----------- | :-------------------- |
| … | … | … |

### O que precisa do desenvolvedor

1. **Dado:** … · **Para qual critério:** … · **Como obter:** passos exatos.
   - **Resposta:**
