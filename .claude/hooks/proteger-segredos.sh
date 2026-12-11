#!/bin/sh
# proteger-segredos.sh · Hook PreToolUse do Claude Code.
#
# Impede que o agente leia, busque ou edite arquivos com segredos (.env e suas variantes,
# .dev.vars, chaves privadas, certificados e arquivos de credenciais), tanto com as
# ferramentas de arquivos quanto com comandos de Bash ou PowerShell.
#
# - Escrito em shell POSIX, sem dependências: roda com sh no macOS e no Linux, e com Git Bash
#   no Windows (o Git para Windows o instala e o Claude Code o usa para os hooks).
# - Falha fechado: se algo inesperado acontecer dentro do script, bloqueia a ação.
# - Código 2 = bloquear (a mensagem de stderr chega ao agente). Código 0 = sem objeção.
# - Arquivos de exemplo que são versionados sem segredos e podem ser lidos:
#   .env.example, .env.sample, .env.template, .env.dist.
#
# Limite: não vê quais arquivos um programa abre por dentro (por exemplo, um script Python
# que carrega o .env). Essa parte fica a cargo das regras do AGENTS.md e da revisão do desenvolvedor.

bloquear() {
  printf '%s\n' "Bloqueado por proteger-segredos.sh: $1. Arquivos com segredos não são lidos, buscados nem editados (AGENTS.md, «Limites de atuação»). Se você precisa de um valor, use um marcador PENDENTE_DESENVOLVEDOR e peça ao desenvolvedor, sem que ele cole o valor no chat." >&2
  exit 2
}

# Valor de texto de um campo do JSON de entrada (sem jq).
campo() {
  printf '%s' "$entrada" |
    sed -n -E "s/.*\"$1\"[[:space:]]*:[[:space:]]*\"(([^\"\\\\]|\\\\.)*)\".*/\\1/p" |
    sed -e 's/\\"/"/g' -e 's#\\/#/#g' -e 's#\\\\#/#g'
}

# O nome corresponde a um arquivo com segredos? O segundo argumento, «palavra», indica
# que vem de um comando: aí não se usa *.env, que bateria com código como process.env.
e_segredo() {
  nome=$(printf '%s' "$1" | tr '\\' '/' | sed 's#.*/##' | tr 'A-Z' 'a-z')
  case "$nome" in
    .env.example*|.env.sample*|.env.template*|.env.dist*) return 1 ;;
    .env|.env.*|.env\**|.envrc|.dev.vars) return 0 ;;
    *.env) [ "$2" = palavra ] && return 1; return 0 ;;
    *.pem|*.key|*.p12|*.pfx|*.jks|*.keystore) return 0 ;;
    id_rsa|id_rsa.*|id_ed25519|id_ed25519.*|id_ecdsa|id_ecdsa.*) return 0 ;;
    credentials.json|secrets.json|secrets.yml|secrets.yaml|secrets.toml|*.tfvars) return 0 ;;
  esac
  return 1
}

revisar_caminho() {
  [ -n "$1" ] || return 0
  if e_segredo "$1"; then bloquear "«$1» contém ou pode conter segredos"; fi
}

# Revisa cada palavra de um comando ou de um padrão de busca.
revisar_texto() {
  palavras=$(printf '%s' "$1" | tr "\"'=<>|;&()," '           ')
  for palavra in $palavras; do
    if e_segredo "$palavra" palavra; then bloquear "o comando ou a busca toca «$palavra»"; fi
  done
}

principal() {
  set -e
  set -f
  entrada=$(cat | tr '\r\n\t' '   ')
  ferramenta=$(campo tool_name)
  case "$ferramenta" in
    Read|Edit|Write|MultiEdit|NotebookEdit)
      revisar_caminho "$(campo file_path)"
      revisar_caminho "$(campo notebook_path)"
      ;;
    Grep|Glob)
      revisar_texto "$(campo path) $(campo glob)"
      [ "$ferramenta" = "Glob" ] && revisar_texto "$(campo pattern)"
      ;;
    Bash|PowerShell)
      revisar_texto "$(campo command)"
      ;;
  esac
  exit 0
}

( principal )
estado=$?
case "$estado" in
  0|2) exit "$estado" ;;
  *)
    printf '%s\n' "Bloqueado por proteger-segredos.sh: o hook falhou de forma inesperada (código $estado) e, por segurança, bloqueou a ação. Avise o desenvolvedor." >&2
    exit 2
    ;;
esac
