#!/bin/sh
# restringir-documentos.sh · Hook PreToolUse do Claude Code.
#
# Impede que o agente crie arquivos Markdown que não estão na lista fechada de
# .claude/hooks/documentos-permitidos.md (por exemplo, um registro de prompts ou notas de
# sessão dentro da pasta de diários).
#
# - Só atua nas zonas de documentação que a lista declara (a raiz, _planejamento/,
#   docs/ e .claude/). O conteúdo do site, como src/content/, fica de fora.
# - Só bloqueia a criação de arquivos novos: editar um que já existe sempre é permitido.
# - Revisa a ferramenta de escrita e os comandos de Bash ou PowerShell que escrevem
#   arquivos (redirecionamentos, tee, Out-File, Set-Content, New-Item, cp, mv, touch…).
# - Escrito em shell POSIX, sem dependências. Falha fechado: se algo inesperado acontecer, ou se
#   a lista estiver faltando, bloqueia a criação.
# - Código 2 = bloquear (a mensagem de stderr chega ao agente). Código 0 = sem objeção.

LISTA_REL=".claude/hooks/documentos-permitidos.md"

bloquear() {
  printf '%s\n' "Bloqueado por restringir-documentos.sh: $1. Só podem ser criados os documentos de $LISTA_REL (AGENTS.md, seção «Documentos permitidos»). Não guarde prompts, notas de sessão, rascunhos nem resumos em arquivos novos. Se você acha que falta um documento, proponha em «Propostas fora do escopo» de _planejamento/00_produto/registro-pendencias.md." >&2
  exit 2
}

campo() {
  printf '%s' "$entrada" |
    sed -n -E "s/.*\"$1\"[[:space:]]*:[[:space:]]*\"(([^\"\\\\]|\\\\.)*)\".*/\\1/p" |
    sed -e 's/\\"/"/g' -e 's#\\/#/#g' -e 's#\\\\#/#g'
}

# Caminho com «/», sem «./» inicial e com a unidade do Windows na forma /c/… para comparar.
normalizar() {
  r=$(printf '%s' "$1" | tr '\\' '/')
  case "$r" in
    [A-Za-z]:/*)
      unidade=$(printf '%s' "$r" | cut -c1 | tr 'A-Z' 'a-z')
      r="/$unidade/$(printf '%s' "$r" | cut -c4-)"
      ;;
  esac
  while :; do
    case "$r" in
      ./*) r=${r#./} ;;
      *) break ;;
    esac
  done
  printf '%s' "${r%/}"
}

# Itens de lista («- `caminho`») de uma seção «## …» da lista.
elementos() {
  awk -v sec="$1" '
    /^## / { dentro = (index($0, "## " sec) == 1); next }
    dentro && /^- `/ { l = $0; sub(/^- `/, "", l); sub(/`.*/, "", l); print l }
  ' "$lista"
}

barras() {
  printf '%s' "$1" | tr -cd '/' | wc -c | tr -d ' '
}

revisar() {
  [ -n "$1" ] || return 0
  case "$1" in
    *.[mM][dD]) ;;
    *) return 0 ;;
  esac
  caminho=$(normalizar "$1")
  case "$caminho" in
    /*)
      case "$caminho" in
        "$raiz"/*) rel=${caminho#"$raiz"/} ;;
        *) return 0 ;;
      esac
      ;;
    *) rel=$caminho ;;
  esac
  [ -e "$raiz/$rel" ] && return 0
  [ -f "$lista" ] || bloquear "não existe $LISTA_REL, então não é possível verificar «$rel»"

  na_zona=nao
  for zona in $(elementos "Zonas"); do
    zona=$(normalizar "$zona")
    case "$zona" in
      .|"")
        case "$rel" in */*) ;; *) na_zona=sim ;; esac
        ;;
      *)
        case "$rel" in "$zona"/*) na_zona=sim ;; esac
        ;;
    esac
  done
  [ "$na_zona" = sim ] || return 0

  nivel=$(barras "$rel")
  for padrao in $(elementos "Padrões"); do
    padrao=$(normalizar "$padrao")
    [ "$(barras "$padrao")" = "$nivel" ] || continue
    # shellcheck disable=SC2254
    case "$rel" in $padrao) return 0 ;; esac
  done
  bloquear "«$rel» não é um documento permitido"
}

# Caminhos .md que um comando poderia escrever. Só são revisados se o comando escreve arquivos.
destinos() {
  case "$1" in
    *'>'*|*tee\ *|*Out-File*|*Set-Content*|*Add-Content*|*New-Item*|*touch\ *|*cp\ *|*mv\ *|*copy\ *|*move\ *|*Copy-Item*|*Move-Item*|*ren\ *|*Rename-Item*) ;;
    *) return 0 ;;
  esac
  for palavra in $(printf '%s' "$1" | tr "\"'=<>|;&(),{}" '             '); do
    case "$palavra" in *.[mM][dD]) printf '%s\n' "$palavra" ;; esac
  done
}

principal() {
  set -e
  set -f
  entrada=$(cat | tr '\r\n\t' '   ')
  ferramenta=$(campo tool_name)
  raiz=$(normalizar "${CLAUDE_PROJECT_DIR:-$(pwd)}")
  lista="$raiz/$LISTA_REL"
  case "$ferramenta" in
    Write|Edit|MultiEdit|NotebookEdit)
      revisar "$(campo file_path)"
      revisar "$(campo notebook_path)"
      ;;
    Bash|PowerShell)
      for destino in $(destinos "$(campo command)"); do
        revisar "$destino"
      done
      ;;
  esac
  exit 0
}

( principal )
estado=$?
case "$estado" in
  0|2) exit "$estado" ;;
  *)
    printf '%s\n' "Bloqueado por restringir-documentos.sh: o hook falhou de forma inesperada (código $estado) e, por segurança, bloqueou a ação. Avise o desenvolvedor." >&2
    exit 2
    ;;
esac
