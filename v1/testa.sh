exec > log.txt 2>&1
adb install t1.apk
adb install -r t2.apk
adb shell dumpsys package br.maximus.financas | grep versionName
echo "chrome --disable-fre --no-default-browser-check --no-first-run" > c; adb push c /data/local/tmp/chrome-command-line; adb shell am set-debug-app --persistent com.android.chrome
P=br.maximus.financas/com.google.androidbrowserhelper.trusted.LauncherActivity
adb shell am start -W -n $P; sleep 30
for i in 1 2 3; do adb shell input tap 200 1420; sleep 1; done; adb exec-out screencap -p > 1.png
adb shell am force-stop com.android.chrome; adb shell svc wifi disable; adb shell svc data disable; sleep 4
adb shell am start -W -n $P; sleep 15; adb exec-out screencap -p > 2.png
exit 0
