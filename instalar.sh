#!/usr/bin/env bash
# Compila o app (debug) e instala em TODOS os aparelhos conectados via adb.
# Uso: ./instalar.sh        (compila e instala)
#      ./instalar.sh -n     (só instala o APK já compilado, sem recompilar)
set -euo pipefail

# Ambiente (não depende do ~/.bashrc, para funcionar em qualquer terminal)
export JAVA_HOME="${JAVA_HOME:-/usr/lib/jvm/java-21-openjdk-amd64}"
export ANDROID_HOME="${ANDROID_HOME:-$HOME/Android/sdk}"
export PATH="$JAVA_HOME/bin:$ANDROID_HOME/platform-tools:$PATH"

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

# Lista aparelhos prontos (estado "device"; ignora "offline" e "unauthorized")
mapfile -t DEVICES < <(adb devices | awk 'NR>1 && $2=="device" {print $1}')
if [ "${#DEVICES[@]}" -eq 0 ]; then
  echo "ERRO: nenhum aparelho conectado. Rode 'adb devices' e confira a depuração sem fio." >&2
  exit 1
fi

FALHAS=0
for D in "${DEVICES[@]}"; do
  echo ">> Instalando em $D ..."
  if adb -s "$D" install -r "$APK"; then
    echo "   OK: $D"
  else
    echo "   FALHOU: $D" >&2
    FALHAS=$((FALHAS + 1))
  fi
done

echo ">> Concluído: ${#DEVICES[@]} aparelho(s), $FALHAS falha(s)."
[ "$FALHAS" -eq 0 ]
