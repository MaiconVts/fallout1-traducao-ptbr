#!/usr/bin/env bash
# Fallout 1 PT-BR: instalador para Linux e macOS (Steam/Proton, Flatpak, GOG via Wine, Heroic, Lutris, CrossOver, fallout1-ce).
# Uso: ./instalar.sh [--jogo "<pasta do jogo>"] [--desinstalar]
# Instala: guarda em backup-ptbr/ o fallout.cfg e o que for substituido, copia DATA/, anota tudo em ptbr-instalados.txt
# e troca language=portuguese no fallout.cfg. --desinstalar apaga o que foi copiado e devolve os originais.
set -e  # sem -u: o bash 3.2 do macOS acusa array vazio
AQUI="$(cd "$(dirname "$0")" && pwd)"
JOGO=""; DESINSTALAR=0
while [ $# -gt 0 ]; do
  case "$1" in
    --jogo) JOGO="${2:-}"; shift 2;;
    --desinstalar) DESINSTALAR=1; shift;;
    *) echo "Argumento desconhecido: $1"; exit 2;;
  esac
done

# acha um nome dentro de uma pasta sem ligar para maiusculas (Linux/macOS diferenciam)
achar() { [ -e "$1/$2" ] && { printf '%s\n' "$2"; return 0; }; [ -d "$1" ] || return 1; ls -1 "$1" 2>/dev/null | grep -i -x -F -- "$2" | head -1; }
eh_jogo() { [ -n "$1" ] && [ -d "$1" ] && [ -n "$(achar "$1" MASTER.DAT)" ]; }

# caminho relativo -> caminho real no jogo, respeitando a caixa das pastas e arquivos que ja existem
real() {
  local base="$1" rel="$2" parte nome
  local IFS='/'
  for parte in $rel; do
    if [ -e "$base/$parte" ]; then base="$base/$parte"; continue; fi
    nome="$(achar "$base" "$parte" || true)"
    base="$base/${nome:-$parte}"
  done
  printf '%s' "$base"
}

candidatos() {
  local h="$HOME" s vdf p m
  for s in "$h/.steam/steam" "$h/.steam/root" "$h/.local/share/Steam" "$h/.var/app/com.valvesoftware.Steam/.local/share/Steam" \
           "$h/snap/steam/common/.local/share/Steam" "$h/Library/Application Support/Steam"; do
    echo "$s/steamapps/common/Fallout"
    vdf="$s/steamapps/libraryfolders.vdf"
    if [ -f "$vdf" ]; then
      grep -o '"path"[[:space:]]*"[^"]*"' "$vdf" | sed 's/.*"\([^"]*\)"$/\1/' | while read -r p; do echo "$p/steamapps/common/Fallout"; done
    fi
  done
  # Wine, Lutris, Heroic, CrossOver, fallout1-ce: procura MASTER.DAT em locais comuns (ate 6 niveis)
  for p in "$h/.wine/drive_c" "$h/Games" "$h/.local/share/lutris" "$h/Library/Application Support/CrossOver/Bottles" \
           "$h/fallout1-ce" "$h/.local/share/fallout1-ce" "/Applications"; do
    [ -d "$p" ] && find "$p" -maxdepth 6 -iname 'master.dat' 2>/dev/null | while read -r m; do dirname "$m"; done
  done
  dirname "$AQUI"; echo "$AQUI"; pwd
}

if [ -n "$JOGO" ]; then
  eh_jogo "$JOGO" || { echo "A pasta informada nao parece ser do Fallout 1 (falta MASTER.DAT): $JOGO"; exit 2; }
else
  ACHADOS=()
  while IFS= read -r c; do
    eh_jogo "$c" || continue
    c="$(cd "$c" && pwd -P)"
    case " ${ACHADOS[*]:-} " in *" $c "*) ;; *) ACHADOS+=("$c");; esac
  done < <(candidatos | awk '!v[$0]++')
  if [ "${#ACHADOS[@]}" -eq 1 ]; then JOGO="${ACHADOS[0]}"
  elif [ "${#ACHADOS[@]}" -gt 1 ]; then
    echo "Achei mais de uma instalacao do Fallout 1:"
    for i in "${!ACHADOS[@]}"; do echo "  [$((i + 1))] ${ACHADOS[$i]}"; done
    read -r -p "Digite o numero da que quer usar: " r
    case "$r" in ''|*[!0-9]*) echo "Escolha invalida. Nada foi alterado."; exit 2;; esac
    [ "$r" -ge 1 ] && [ "$r" -le "${#ACHADOS[@]}" ] || { echo "Escolha invalida. Nada foi alterado."; exit 2; }
    JOGO="${ACHADOS[$((r - 1))]}"
  else
    echo "Nao achei o Fallout 1 sozinho."
    read -r -p "Cole aqui o caminho da pasta do jogo (a que tem MASTER.DAT): " JOGO
    JOGO="${JOGO%\"}"; JOGO="${JOGO#\"}"
    eh_jogo "$JOGO" || { echo "Essa pasta nao parece ser do Fallout 1. Nada foi alterado."; exit 2; }
  fi
fi
echo "=== Fallout 1 PT-BR: traducao e dublagem ==="
echo "Jogo: $JOGO"
LISTA="$JOGO/ptbr-instalados.txt"; BKP="$JOGO/backup-ptbr"
CFGN="$(achar "$JOGO" fallout.cfg || true)"; CFG="$JOGO/${CFGN:-fallout.cfg}"

if [ "$DESINSTALAR" = 1 ]; then
  [ -f "$LISTA" ] || { echo "A traducao nao esta instalada nesta pasta (nao achei ptbr-instalados.txt)."; exit 1; }
  tr -d '\r' < "$LISTA" | while IFS= read -r rel; do
    [ -n "$rel" ] || continue
    rel="${rel//\\//}"; rm -f "$(real "$JOGO" "$rel")"
  done
  if [ -d "$BKP" ]; then
    (cd "$BKP" && find . -type f | sed 's|^\./||') | while IFS= read -r rel; do
      alvo="$(real "$JOGO" "$rel")"; mkdir -p "$(dirname "$alvo")"; cp -p "$BKP/$rel" "$alvo"
    done
    rm -rf "$BKP"
  fi
  # apaga as pastas que ficaram vazias (so as criadas pela traducao)
  tr -d '\r' < "$LISTA" | sed 's|\\|/|g' | while IFS= read -r rel; do [ -n "$rel" ] && dirname "$rel"; done | sort -u -r | while IFS= read -r d; do
    while [ "$d" != "." ] && [ -n "$d" ]; do rmdir "$(real "$JOGO" "$d")" 2>/dev/null || break; d="$(dirname "$d")"; done
  done
  rm -f "$LISTA"
  echo "Desinstalado. O jogo voltou ao estado de antes (fallout.cfg e arquivos originais restaurados)."
  exit 0
fi

[ -d "$AQUI/DATA" ] || { echo "Nao achei a pasta DATA ao lado deste instalador. Descompacte o ZIP inteiro e rode de novo."; exit 1; }
JA="$(mktemp)"; [ -f "$LISTA" ] && tr -d '\r' < "$LISTA" | sed 's|\\|/|g' | tr 'A-Z' 'a-z' > "$JA"
mkdir -p "$BKP"
[ -f "$CFG" ] && [ ! -f "$BKP/fallout.cfg" ] && cp -p "$CFG" "$BKP/fallout.cfg"
NOVA="$(mktemp)"; N=0; S=0
while IFS= read -r rel; do
  alvo="$(real "$JOGO" "$rel")"
  if [ -f "$alvo" ] && ! grep -q -i -x -F -- "$rel" "$JA"; then
    if [ ! -f "$BKP/$rel" ]; then mkdir -p "$(dirname "$BKP/$rel")"; cp -p "$alvo" "$BKP/$rel"; S=$((S + 1)); fi
  fi
  [ -d "${alvo%/*}" ] || mkdir -p "${alvo%/*}"; cp "$AQUI/$rel" "$alvo"
  printf '%s\n' "$rel" >> "$NOVA"; N=$((N + 1))
  [ $((N % 500)) -eq 0 ] && echo "  $N arquivos..."
done < <(cd "$AQUI" && find DATA -type f | sort)
mv "$NOVA" "$LISTA"; rm -f "$JA"
if [ -f "$CFG" ]; then
  # troca so o valor (o resto da linha, inclusive o CR do Windows, fica como estava)
  B=""; sed -b -n 1p "$CFG" >/dev/null 2>&1 && B="-b"  # GNU sed no Windows (Git Bash) tiraria o CR sem -b
  T="$(mktemp)"
  if grep -q -i '^language=' "$CFG"; then
    sed $B 's/^\([Ll][Aa][Nn][Gg][Uu][Aa][Gg][Ee]=\)[A-Za-z_]*/\1portuguese/' "$CFG" > "$T"
  else
    CR=""; [ "$(head -c 2000 "$CFG" | od -An -c | grep -c -F '\r')" != 0 ] && CR="$(printf '\r')"
    cp "$CFG" "$T"; printf '[system]%s\nlanguage=portuguese%s\n' "$CR" "$CR" >> "$T"
  fi
  cat "$T" > "$CFG"; rm -f "$T"
else
  echo "Aviso: fallout.cfg nao existe; abra o jogo uma vez e rode o instalador de novo."
fi
echo "Instalado! $N arquivos copiados ($S originais guardados em backup-ptbr). Abra o jogo normalmente."
echo "Para voltar ao original: ./desinstalar.sh"
