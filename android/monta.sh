#!/bin/bash
# Monta o APK sem assinatura. A assinatura é feita fora daqui, com a chave do dono.
set -euo pipefail
cd "$(dirname "$0")"
BT=$(ls -d "$ANDROID_HOME"/build-tools/3[4-6].* | sort -V | tail -1)
PL=$(ls -d "$ANDROID_HOME"/platforms/android-3[4-6]/android.jar | sort -V | head -1)
echo "$BT $PL"
rm -rf saida && mkdir -p saida/assets saida/classes
cp ../index.html ../fonte.woff2 ../logo-louro.png ../icone-louro-*.png ../manifest.webmanifest saida/assets/
"$BT/aapt2" compile --dir res -o saida/res.zip
"$BT/aapt2" link -o saida/base.apk -I "$PL" --manifest AndroidManifest.xml --java saida/gen -A saida/assets saida/res.zip
javac --release 11 -classpath "$PL" -d saida/classes $(find src saida/gen -name '*.java')
"$BT/d8" --release --min-api 26 --lib "$PL" --output saida $(find saida/classes -name '*.class')
(cd saida && zip -q -j base.apk classes.dex)
"$BT/zipalign" -f -p 4 saida/base.apk saida/sem-assinatura.apk
cp "$BT/lib/apksigner.jar" saida/
