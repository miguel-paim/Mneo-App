# Documentos permitidos

Lista fechada dos arquivos Markdown que podem existir nas zonas de documentação do projeto. É a fonte única desta regra:

- `restringir-documentos.sh` lê esta lista a cada escrita e bloqueia os `.md` novos que não batem com nenhum padrão.
- `settings.json` permite editar sem consulta só estes padrões dentro de `_planejamento/`.
- A tabela «Documentos permitidos» do `AGENTS.md` resume esta lista.

Nenhum agente edita este arquivo. Para aprovar um documento novo, o desenvolvedor adiciona o padrão dele aqui e na tabela do `AGENTS.md`.

## Como ler os padrões

- Os caminhos são relativos à raiz do repositório e usam `/`.
- `*` substitui qualquer texto dentro de um mesmo nível de pasta: `epica-*/` bate com `epica-01-fundacao/`, mas não com duas pastas.
- Só contam as linhas de lista que começam com um caminho entre crases.

## Zonas de documentação

Fora destas pastas (por exemplo, o conteúdo do site em `src/content/`) a regra não se aplica.

- `./` (só a raiz, sem subpastas)
- `_planejamento/`
- `docs/`
- `.claude/`

## Padrões

### Raiz

- `AGENTS.md`
- `DESIGN.md`
- `README.md`

### .claude/

- `.claude/README.md`
- `.claude/commands/*.md`
- `.claude/hooks/documentos-permitidos.md`

### _planejamento/

- `_planejamento/README.md`
- `_planejamento/modelos/*.md`
- `_planejamento/00_produto/produto.md`
- `_planejamento/00_produto/registro-pendencias.md`
- `_planejamento/00_produto/registro-arquivo.md`
- `_planejamento/00_produto/decisoes.md`
- `_planejamento/00_produto/propostas-documentos-protegidos.md`
- `_planejamento/00_produto/auditoria-tecnica.md`
- `_planejamento/00_produto/auditorias/auditoria-*.md`
- `_planejamento/10_epicas/epica-*/definicao-epica-*.md`
- `_planejamento/10_epicas/epica-*/iteracao-*.md`
- `_planejamento/10_epicas/epica-*/diarios/diario-*.md`
- `_planejamento/20_especificacoes/spec-*.md`
