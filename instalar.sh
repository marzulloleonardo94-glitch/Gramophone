#!/usr/bin/env bash
# Compila o app (debug) e instala em TODOS os aparelhos conectados (USB ou sem fio),
# usando o adb.exe do Windows.
# Uso: ./instalar.sh        (compila e instala)
#      ./instalar.sh -n     (só instala o APK já compilado, sem recompilar)
set -euo pipefail

# Ambiente (não depende do ~/.bashrc, para funcionar em qualquer terminal)
export JAVA_HOME="${JAVA_HOME:-/usr/lib/jvm/java-21-openjdk-amd64}"
export ANDROID_HOME="${ANDROID_HOME:-$HOME/Android/sdk}"
export PATH="$JAVA_HOME/bin:$PATH"

# Usa o adb.exe do WINDOWS (enxerga USB e sem fio; o adb do WSL não vê USB).
# Procura no PATH e, se não achar, na pasta do winget (Google.PlatformTools).
ADB=$(command -v adb.exe || true)
if [ -z "$ADB" ]; then
  ADB=$(ls /mnt/c/Users/*/AppData/Local/Microsoft/WinGet/Packages/Google.PlatformTools*/platform-tools/adb.exe 2>/dev/null | head -n 1 || true)
fi
if [ -z "$ADB" ]; then
  echo "ERRO: adb.exe do Windows não encontrado (winget install Google.PlatformTools)." >&2
  exit 1
fi

cd "$(dirname "$0")"

if [ "${1:-}" != "-n" ]; then
  echo ">> Compilando (assembleDebug)..."
  ./gradlew assembleDebug --console=plain
fi

# Pega o APK debug mais recente
APK=$(ls -t app/build/outputs/apk/debug/*.apk 2>/dev/null | head -n 1 || true)
if [ -z "$APK" ]; then
  echo "ERRO: nenhum APK encontrado em app/build/outputs/apk/debug/" >&2
  exit 1
fi
echo ">> APK: $APK"
APK_WIN=$(wslpath -w "$(realpath "$APK")")   # adb.exe precisa de caminho Windows

# Lista aparelhos prontos (estado "device"; ignora "offline" e "unauthorized")
mapfile -t DEVICES < <("$ADB" devices | tr -d '\r' | awk 'NR>1 && $2=="device" {print $1}')
if [ "${#DEVICES[@]}" -eq 0 ]; then
  echo "ERRO: nenhum aparelho conectado. Rode 'adb.exe devices' e confira a depuração sem fio." >&2
  exit 1
fi

FALHAS=0
for D in "${DEVICES[@]}"; do
  echo ">> Instalando em $D ..."
  if "$ADB" -s "$D" install -r "$APK_WIN"; then
    echo "   OK: $D"
  else
    echo "   FALHOU: $D" >&2
    FALHAS=$((FALHAS + 1))
  fi
done

echo ">> Concluído: ${#DEVICES[@]} aparelho(s), $FALHAS falha(s)."
[ "$FALHAS" -eq 0 ]
