#!/bin/bash
# Instala no emulador e tira fotos da tela.
set -x
cd "$(dirname "$0")"
adb install -r saida/teste.apk
adb logcat -c
adb shell am start -W -n br.maximus.financas/.MainActivity
sleep 25; adb exec-out screencap -p > saida/tela1.png
S=$(adb shell wm size | grep -o '[0-9]*x[0-9]*' | tail -1); W=${S%x*}; H=${S#*x}
for k in 1 2 3; do adb shell input tap $((W/6)) $((H*${1:-58}/100)); sleep 1; done
sleep 2; adb exec-out screencap -p > saida/tela2.png
adb shell pidof br.maximus.financas > saida/pid.txt
adb logcat -d | grep -iE "AndroidRuntime|chromium|maximus" | tail -60 > saida/log.txt
exit 0
