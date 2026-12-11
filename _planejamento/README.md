# _planejamento · Guia da documentação do projeto

Esta pasta contém tudo o que um agente de IA ou uma pessoa precisa para saber **o que se constrói, por quê, em que ordem e o que já foi feito**. Ela não contém código e não é publicada.

> Se este arquivo divergir de `00_produto/registro-pendencias.md` sobre o estado do trabalho, prevalece o registro. Sobre as regras da pasta, prevalece este arquivo.

---

## 1. Estrutura

```text
_planejamento/
├── README.md                              Este guia e suas regras
├── modelos/                               Modelos dos documentos que se repetem
├── 00_produto/
│   ├── produto.md                         O que é o produto, para quem e o que não é
│   ├── registro-pendencias.md             Backlog e fonte única de verdade do trabalho pendente
│   ├── registro-arquivo.md                Linhas antigas do registro (épicas fechadas, histórico)
│   ├── decisoes.md                        Registro de Decisões Arquiteturais (RDA)
│   ├── propostas-documentos-protegidos.md Mudanças propostas aos documentos protegidos
│   ├── auditoria-tecnica.md               Índice de auditorias e estado dos achados
│   └── auditorias/
│       └── auditoria-NN.md                Cada auditoria completa
├── 10_epicas/
│   └── epica-XX-nome/
│       ├── definicao-epica-XX.md
│       ├── iteracao-XX-YY-descricao.md
│       └── diarios/
│           ├── diario-XX-YY.md
│           ├── diario-XX-YY-sufixo.md     Diários adicionais da mesma iteração
│           └── diario-XX-fechamento.md    Fechamento da épica
└── 20_especificacoes/
    └── spec-funcionalidade.md             Comportamento esperado de cada funcionalidade
```

`registro-arquivo.md`, `propostas-documentos-protegidos.md` e a pasta `auditorias/` só são criados quando forem necessários, com o seu modelo.

## 2. Conteúdo de cada pasta

### 2.1 `00_produto/`

Documentos vivos que descrevem o produto completo.

1. **`produto.md`:** propósito, o que é, o que não é, público, idioma e tom, indicadores de sucesso e marcos. Muda pouco e é consultado em caso de dúvida de escopo.
2. **`registro-pendencias.md`:** estado das épicas abertas e suas iterações, épicas fechadas, backlog priorizado, dados pendentes do negócio, decisões a tomar, propostas fora do escopo e histórico. É o primeiro documento lido e o último atualizado em cada trabalho.
3. **`registro-arquivo.md`:** as linhas que saem do registro para que ele não cresça sem controle (seção 5.2). O que foi arquivado não é editado.
4. **`decisoes.md`:** cada decisão técnica relevante como um RDA numerado. O `RDA-001` registra o nível de processo do projeto.
5. **`propostas-documentos-protegidos.md`:** as mudanças que os agentes propõem aos documentos protegidos e o estado de cada uma (seção 4.5).

### 2.2 `10_epicas/`

Uma subpasta por épica, com nome descritivo em ASCII (`epica-01-fundacao/`). Cada uma contém sua definição, suas iterações e a pasta `diarios/`, com os diários das iterações e o de fechamento. Tudo de uma épica fica junto.

### 2.3 `modelos/`

Os modelos dos documentos criados durante o projeto (seção 6). São protegidos, como este arquivo: nenhum agente os edita, e todo documento novo parte do seu modelo.

### 2.4 Auditorias

`00_produto/auditoria-tecnica.md` é o índice: lista as auditorias e traz a tabela de achados com o estado de cada um. Cada auditoria completa fica em `00_produto/auditorias/auditoria-NN.md`.

### 2.5 `20_especificacoes/`

Uma especificação por funcionalidade que tem lógica, regras de negócio, vários caminhos possíveis ou endpoints JSON. Ela descreve como o produto deve se comportar, não quando foi construído: várias iterações podem implementar ou mudar a mesma especificação. Os endpoints JSON internos são descritos na especificação da funcionalidade que os usa (método, rota, entrada, resposta e erros principais), seguindo as convenções da seção 15 do `AGENTS.md`.

## 3. Convenções

- **Numeração:** épicas `01`–`99`; iterações `XX-YY`, em que `XX` é a épica e `YY` o número sequencial.
- **Nomes de arquivos e pastas:** minúsculas, hífens e apenas caracteres ASCII, sem acentos nem ç (`epica-02-design-contas/`). O conteúdo leva acentos normalmente.
- **Documentos permitidos:** só existem os arquivos `.md` de `.claude/hooks/documentos-permitidos.md` (seção 5.1).
- **Iterações:** `iteracao-XX-YY-descricao-curta.md`.
- **Tamanho máximo de uma iteração:** um único objetivo, um resultado que o desenvolvedor revisa em cerca de 30 minutos e **no máximo 8 tarefas**. Uma iteração que passa disso é dividida em duas ou mais antes de começar, cada uma com seu objetivo e seus critérios.
- **Detalhamento das iterações:** só as iterações da épica em andamento são escritas em detalhe; as das demais épicas ficam nomeadas na tabela da sua definição. As iterações de cada épica seguinte são geradas todas juntas ao fechar a anterior (seção 4.4).
- **Especificações:** `spec-nome-da-funcionalidade.md`. Critérios de aceitação com ID curto (`CA-01`), que as iterações citam.
- **Diários:** em `10_epicas/epica-XX-nome/diarios/`. `diario-XX-YY.md` para o primeiro da iteração; os seguintes levam um sufixo descritivo (`diario-XX-YY-correcao.md`, `diario-XX-YY-producao.md`) e, se o sufixo se repetir, um número (`diario-XX-YY-ajustes-2.md`). O de fechamento é `diario-XX-fechamento.md`. A data vai dentro do arquivo, não no nome.
- **Estados de trabalho:** `Pendente`, `Em andamento`, `Bloqueada`, `Em revisão`, `Concluída`, `Descartada`. O agente deixa as iterações `Em revisão`; quem as passa para `Concluída` é o desenvolvedor.
- **Estados de uma especificação:** `Rascunho`, `Aprovada`, `Vigente`, `Substituída`.
- **Datas:** formato ISO `AAAA-MM-DD`, no fuso horário de São Paulo (`America/Sao_Paulo`).
- **Idioma:** português do Brasil em toda a documentação.
- **Branches:** `iteracao/XX-YY-descricao-curta`, ou `correcao/descricao-curta` para uma correção fora de iteração. A criação exige aprovação do desenvolvedor. O merge em `main` é feito pelo desenvolvedor.
- **Commits:** `Épica N - Iteração NN-NN: descrição`, `Épica N - Fechamento: descrição` ao fechar uma épica, ou `Correção: descrição` fora de iteração; uma linha de no máximo 200 caracteres. Só o desenvolvedor faz commits.
- **Marcadores de dados faltantes:** `PENDENTE_NEGOCIO` (dados do produto ou do negócio) e `PENDENTE_DESENVOLVEDOR` (decisões técnicas ou de design). Todo marcador é registrado em `registro-pendencias.md`.

## 4. Ciclos de trabalho

### 4.1 Uma iteração

Uma iteração é uma unidade de trabalho que pode ser revisada de uma vez: uma sessão, um marco ou um bloco funcional. Não tem duração fixa. No Claude Code, o atalho é `/iteracao XX-YY`.

1. O desenvolvedor marca a iteração como `Em andamento` em `registro-pendencias.md` (ou pede ao agente que o faça).
2. O agente lê o `AGENTS.md`, o registro, a iteração, sua especificação e os RDA relacionados.
3. O agente confere a **definição de pronta** do `AGENTS.md`: objetivo claro, critérios verificáveis, especificação `Aprovada` se houver, dependências concluídas, dados do negócio disponíveis e tamanho dentro do máximo. Se algo falhar, não começa: avisa o que falta e propõe como resolver (pedir a aprovação, registrar o dado pendente, dividir a iteração).
4. O agente executa **a iteração completa**: segue o plano técnico e as tarefas aplicando os padrões de qualidade do `AGENTS.md`, implementa, verifica conforme a definição de concluído (inclusive em produção, se tiver como) e escreve o diário com a revisão na pasta `diarios/` da épica.
5. Só se não conseguiu obter um dado de produção depois de tentar por todos os meios, ele preenche a seção «Evidência do desenvolvedor» da iteração (seção 5.5).
6. O agente atualiza o registro (estado, backlog, histórico) e, se for o caso, a especificação (para `Vigente` quando todos os critérios forem cumpridos), os RDA e as auditorias.
7. O agente deixa a iteração `Em revisão` e propõe a mensagem de commit.
8. Se for a última iteração da épica, o agente segue com o fechamento da épica e a proposta da seguinte (seção 4.4), na mesma entrega.
9. O desenvolvedor revisa, faz commit, push e merge, e marca a iteração como `Concluída`.

### 4.2 Uma funcionalidade nova

1. Ela entra no backlog com sua prioridade.
2. Quando chega a vez dela, o agente redige a especificação em `Rascunho`, incluindo os endpoints JSON que ela usar.
3. O desenvolvedor aprova a especificação (`Aprovada`).
4. É criada a iteração que a implementa, com plano técnico, tarefas e os critérios que ela cita.
5. Segue-se o ciclo da seção 4.1.

### 4.3 Uma mudança ou uma correção

1. **Entender** o pedido. Se for um erro, reproduzi-lo antes de corrigir.
2. **Identificar** as funcionalidades, componentes e documentos afetados.
3. **Classificar** com uma pergunta: depois da mudança, a especificação e os RDA continuam descrevendo bem o sistema?
   - **Menor (sim):** o código não cumpria o especificado, um texto, um ajuste dentro do `DESIGN.md`. A especificação não muda. Linha do tipo `Correção` no backlog, implementação, verificação contra os critérios existentes e uma linha de histórico. Diário breve só se houve medições ou decisões que vale guardar.
   - **Significativa (não):** muda o comportamento esperado, uma regra de negócio, um endpoint, o modelo de dados ou a arquitetura. Primeiro se atualiza a especificação (que volta para `Rascunho` até o desenvolvedor aprovar) ou se propõe um RDA. Se afetar um documento protegido, registra-se a proposta (seção 4.5). Depois a mudança é trabalhada como uma iteração, com plano, tarefas e diário.
   - **Na dúvida,** pergunta-se antes de tocar no código.
4. **Atualizar** só os documentos afetados.
5. **Implementar, verificar e registrar.** Uma correção que não pertence à iteração ativa usa a branch `correcao/descricao-curta` e o commit `Correção: descrição`.

### 4.4 Fechamento de uma épica e planejamento da seguinte

É ativado em dois casos: como passo final da última iteração de uma épica, ou quando o desenvolvedor pede («planeje a próxima épica», ou o comando `/proxima-epica` no Claude Code). Se a épica ainda tiver iterações não concluídas, o agente avisa e não a fecha.

1. **Diário de fechamento.** O agente escreve `diarios/diario-XX-fechamento.md` com o modelo `modelos/diario-fechamento.md`: critério de conclusão verificado com evidência, achados abertos, decisões do desenvolvedor e revisão no fechamento (resultado, o que se aprendeu e o que muda no backlog ou nas próximas épicas). A definição da épica só aponta para esse arquivo. Se a revisão mudar algo, o agente aplica no registro na mesma passada; se ela justificar mudar um documento protegido, registra a proposta (seção 4.5).
2. **Leitura.** Lê o `AGENTS.md`, o `README.md`, o `DESIGN.md`, a definição da próxima épica, o backlog, as especificações relacionadas e os RDA vigentes.
3. **Revisão como especialista.** Antes de propor, revisa cada iteração como um desenvolvedor sênior especialista no stack do `AGENTS.md`, contra os «Padrões de qualidade»: responsabilidades e padrões adequados, testes, segurança, dívida técnica herdada e **sem superengenharia** (um padrão, uma camada ou uma dependência só se resolverem um problema real do projeto).
4. **Proposta.** Apresenta no chat as iterações da próxima épica: número, nome e objetivo em uma linha, itens do backlog que ela cobre e de qual especificação ou dado do negócio cada uma precisa, mais uma seção «Revisão técnica do especialista» com o que ajustou e por quê. Toda iteração respeita o tamanho máximo (seção 3); a que não couber já vem dividida na proposta.
5. **Iterações que já existem.** Se a próxima épica já tiver iterações escritas em detalhe, elas não são refeitas: o agente as revisa à luz da revisão no fechamento e só propõe ajustes se algo mudou. Se nada mudou, ele diz isso.
6. **Aprovação.** O agente espera a aprovação do desenvolvedor. Se ele ajustar a lista, o agente corrige.
7. **Geração.** Com a aprovação, o agente gera de uma vez todos os arquivos de iteração da próxima épica com `modelos/iteracao.md` e, na mesma passada, atualiza a tabela de iterações da definição da épica, o registro (as linhas da épica fechada vão para `registro-arquivo.md` e a épica fica em «Épicas fechadas»; as iterações novas entram na tabela de estado e no backlog) e uma linha de histórico.
8. **Preparação.** O agente revisa cada iteração gerada contra a definição de pronta do `AGENTS.md`. O que faltar por causas externas (uma especificação a aprovar, um dado do negócio) é registrado em «Decisões a tomar» ou «Dados pendentes do negócio», e a iteração fica `Pendente` até ser resolvido.

Se não houver próxima épica, o agente revisa o backlog: se ainda houver itens comprometidos, propõe uma épica nova com sua definição; se não houver, avisa para que o desenvolvedor encerre o projeto ou o passe para manutenção.

### 4.5 Uma proposta de mudança a um documento protegido

Os documentos protegidos (`AGENTS.md`, `DESIGN.md`, `README.md`, este arquivo, `modelos/` e `.claude/`) não são editados por nenhum agente.

1. Se o arquivo não existir, o agente cria `00_produto/propostas-documentos-protegidos.md` com o modelo.
2. Adiciona a proposta com o próximo número (`P-001`, `P-002`…): documento, seção, motivo, o texto atual copiado literalmente e o texto proposto, além da linha `Pendente` na tabela de estado.
3. Avisa o desenvolvedor na entrega. Os diários apontam para a proposta, sem repeti-la.
4. O desenvolvedor aplica ou descarta a proposta e muda o estado com a data.

### 4.6 Auditoria de uma épica

Antes de fechar cada épica (ou quando o desenvolvedor pedir, com `/auditar-epica` no Claude Code), é feita uma auditoria em uma sessão nova, sem o contexto de quem construiu a épica.

1. O auditor lê as fontes de verdade (iterações, diários, RDA, especificações, `AGENTS.md`, `DESIGN.md`) e **verifica com medições reais**, não com o que dizem os diários, cada critério marcado como cumprido.
2. Revisa os padrões de qualidade, a dívida técnica, a conformidade com o `DESIGN.md` e o `AGENTS.md` e os arquivos `.md` que não estejam na lista de documentos permitidos.
3. Escreve `00_produto/auditorias/auditoria-NN.md` com `modelos/auditoria.md` e adiciona os achados ao índice de `auditoria-tecnica.md`.
4. Não corrige nada durante a auditoria. Os achados Altos e Médios entram no backlog, e o desenvolvedor decide o que é corrigido antes do fechamento.

## 5. Regras de manutenção

### 5.1 Documentos permitidos

- Só existem os arquivos `.md` de `.claude/hooks/documentos-permitidos.md`, resumidos na seção «Documentos permitidos» do `AGENTS.md`. Nenhum agente cria outro: nada de registros de prompts, notas de sessão, rascunhos ou resumos.
- Se um agente achar que falta um documento, ele o propõe em «Propostas fora do escopo» do registro. Para aprovar, o desenvolvedor adiciona o padrão à lista e ao `AGENTS.md`.
- Todo documento novo parte do seu modelo em `modelos/`.

### 5.2 Registro de pendências e backlog

- O backlog diz **o que** falta e em que ordem; a tabela de estado diz **como está** cada iteração. Um item atribuído a uma iteração mostra o número dela, e ao fechar a iteração atualizam-se na mesma passada a linha dela e as do backlog que ela cobriu.
- Os itens do backlog não levam IDs, pontos nem estimativas. A coluna «Depende de» indica os itens que precisam vir antes. Os concluídos ficam no fim da tabela, com estado `Concluída`, até a épica deles ser fechada.
- Uma proposta fora do escopo aprovada vai para o backlog, com uma linha de histórico.
- O histórico tem **uma linha por mudança**, com o link do diário que traz o detalhe. Medições, decisões e ressalvas vão no diário, não no histórico.
- Cada campo do cabeçalho ocupa uma única linha.
- Nada é apagado. Se uma mudança anterior perder efeito, adiciona-se uma linha nova que diz isso.
- A tabela de estado aponta para todos os diários de cada iteração.
- **Para não crescer sem controle:** ao fechar uma épica, as linhas dela na tabela de estado e os itens concluídos do backlog vão para `registro-arquivo.md` (criado com um cabeçalho e as mesmas tabelas), e a épica fica resumida em «Épicas fechadas». Quando o histórico passar de 50 linhas, as mais antigas também vão para o arquivo. O que foi arquivado não é editado.

### 5.3 Decisões (RDA)

- Numeração sequencial: `RDA-001`, `RDA-002`… Antes de criar um, confira o último número usado.
- Um RDA aceito não é contradito: ele é substituído por um novo que o declare «Substituído por RDA-XXX» (ou «Substituído parcialmente»), e o antigo recebe uma linha que aponta para o novo.
- As atualizações vão no fim do RDA como «**Atualização AAAA-MM-DD:** …», breves. Se um RDA acumular várias atualizações de fundo, ele é substituído por um novo.
- A tabela índice no início do arquivo é mantida em dia.
- Uma mudança de nível de processo é registrada como um RDA novo que substitui o `RDA-001` (ou o que o tenha substituído).

### 5.4 Diários

- São escritos ao fim de cada trecho de trabalho, com `modelos/diario.md`, na pasta `diarios/` da épica.
- Não são editados depois de entregues: as correções vão em um diário novo com sufixo.
- Registram medições reais. «Verificado» sem dizer como e onde não vale.
- A caixa de um critério só é marcada se ele foi medido.
- As seções opcionais do modelo (migrações, diferenças em relação ao planejado, o que não pôde ser verificado, revisão manual, deploy) são usadas quando se aplicam e apagadas quando não.
- Terminam com uma revisão breve: resultado frente ao objetivo, o que se aprendeu e o que muda para o que vem depois. Se algo mudar (o backlog, uma especificação, a ordem das iterações), a mudança é aplicada na mesma passada.
- São breves: saídas longas de comandos não são coladas; resume-se a medição que importa.

### 5.5 Evidência do desenvolvedor

**Por padrão, uma iteração é executada por completo.** O agente resolve tudo sozinho, inclusive as verificações em produção que puder fazer com as ferramentas permitidas.

Pedir dados ao desenvolvedor é **a exceção**, porque cada pedido dá trabalho a ele. Só cabe quando as duas condições são cumpridas:

1. O trabalho exige comparar o que foi feito localmente com informações de produção (o painel do Alwaysdata, uma notificação recebida em um celular real, uma conta à qual o agente não tem acesso).
2. O agente tentou obter essa informação por todos os meios ao seu alcance e não conseguiu.

Nesse caso, o agente:

1. Termina e registra no diário tudo o que conseguiu fazer.
2. Preenche a seção **«Evidência do desenvolvedor»** do arquivo da iteração: data e hora dos testes, commit implantado, **o que tentou e por que não conseguiu** (sem isso o pedido não é válido), que dado precisa, para qual critério e os passos exatos para obtê-lo com o menor esforço.
3. Deixa a iteração `Em revisão` e avisa.
4. Quando o desenvolvedor responder nessa seção, consolida tudo em um diário novo (`diario-XX-YY-producao.md`).

Não são criados arquivos de evidência separados.

### 5.6 Auditorias

- Cada auditoria completa fica em `00_produto/auditorias/auditoria-NN.md` e não é editada depois de entregue.
- **Antes de adicionar uma auditoria, procure o último número no índice de `auditoria-tecnica.md` e some um.** Os IDs dos achados têm o formato `AUD-NN-MMM` (auditoria e número sequencial) e nunca são reutilizados.
- O estado dos achados só é atualizado na tabela do índice. Um achado é fechado indicando onde: «Resolvido em XX-YY» ou «Resolvido em RDA-XXX», com a evidência mínima. «Risco aceito» só se o desenvolvedor aceitou e isso estiver registrado.
- Severidade: Alta (bloqueia a publicação ou afeta o usuário ou o negócio), Média (afeta qualidade ou desempenho), Baixa (melhoria).

### 5.7 Especificações

- Nascem em `Rascunho`. O agente pode redigi-las; o desenvolvedor as aprova. Nada é implementado a partir de uma especificação em `Rascunho`.
- Passam para `Vigente` quando a implementação cumpre todos os critérios, e voltam para `Rascunho` se uma mudança significativa as modificar.
- Descrevem o comportamento atual, sem tabela de histórico: a rastreabilidade está nos diários e no registro.
- As seções que não agregam são apagadas. O mínimo é problema, comportamento esperado e critérios de aceitação.
- Uma funcionalidade refeita do zero deixa a especificação antiga como `Substituída`, com link para a nova.

## 6. Modelos

Todo documento que se repete parte do seu modelo em `modelos/`. As notas em bloco de citação (`>`) de cada modelo explicam quando usar uma seção opcional e são apagadas ao escrever o documento.

| Modelo | Para quê | Onde é salvo |
| :----- | :------- | :----------- |
| `iteracao.md` | Uma iteração | `10_epicas/epica-XX-nome/iteracao-XX-YY-descricao.md` |
| `definicao-epica.md` | Uma épica nova | `10_epicas/epica-XX-nome/definicao-epica-XX.md` |
| `diario.md` | O que aconteceu em um trecho de trabalho | `10_epicas/epica-XX-nome/diarios/diario-XX-YY.md` |
| `diario-fechamento.md` | O fechamento de uma épica | `10_epicas/epica-XX-nome/diarios/diario-XX-fechamento.md` |
| `rda.md` | Uma decisão técnica | No fim de `00_produto/decisoes.md` |
| `propostas-documentos-protegidos.md` | O arquivo de propostas, ao criar a primeira | `00_produto/propostas-documentos-protegidos.md` |
| `auditoria.md` | Uma auditoria | `00_produto/auditorias/auditoria-NN.md` |
| `especificacao.md` | O comportamento esperado de uma funcionalidade | `20_especificacoes/spec-funcionalidade.md` |
