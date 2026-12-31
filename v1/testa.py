import subprocess as S, re, time
A = lambda *a: S.run(['adb', *a], capture_output=True)


def foto(n):
    open(f'{n}.png', 'wb').write(A('exec-out', 'screencap', '-p').stdout)


def toca(t, n=7):
    for _ in range(n):
        A('shell', 'uiautomator', 'dump', '/sdcard/u.xml')
        x = A('exec-out', 'cat', '/sdcard/u.xml').stdout.decode(errors='ignore')
        for m in re.finditer(r'<node [^>]*>', x):
            if re.search(r'(text|content-desc)="(' + t + ')', m[0]):
                b = list(map(int, re.findall(r'\d+', re.search(r'bounds="([^"]+)"', m[0])[1])))
                if b[2] > b[0]:
                    A('shell', 'input', 'tap', str((b[0] + b[2]) // 2), str((b[1] + b[3]) // 2))
                    print('tocou', t, flush=True)
                    time.sleep(3)
                    return True
        time.sleep(2)
    print('NAO ACHOU', t, flush=True)
    return False


open('c', 'w').write('chrome --disable-fre --no-default-browser-check --no-first-run\n')
A('push', 'c', '/data/local/tmp/chrome-command-line')
A('shell', 'am', 'set-debug-app', '--persistent', 'com.android.chrome')
W = 'https://maxsilva2000.github.io/'
APPS = (('br.maximus.financas', 'minhas-financas/', 'Maximus_Financas'),
        ('br.maximus.biblioteca', 'maximus-biblioteca-escolar/', 'Maximus_Biblioteca_Escolar'),
        ('br.maximus.cadernodecampo', 'MaximusCadernodeCampo/', 'Maximus_Caderno_de_Campo'))
for n, (pk, site, arq) in enumerate(APPS[:1]):
    r = S.run(['curl', '-sfLo', arq + '.apk', W + site + 'apk/' + arq + '_3.0.apk']).returncode
    print(arq, 'baixou', r, A('install', '-r', arq + '.apk').stdout.decode()[-40:], flush=True)
    P = pk + '/com.google.androidbrowserhelper.trusted.LauncherActivity'
    A('shell', 'am', 'start', '-W', '-n', P)
    time.sleep(25)
    foto(f'{n}a')
    A('shell', 'am', 'force-stop', 'com.android.chrome')
    A('shell', f'am start -W -a android.intent.action.VIEW -d "{W}{site}?apk=20" -n {P}')
    time.sleep(18)
    foto(f'{n}b')
    if n == 0:
        q = lambda: A('shell', f'dumpsys package {pk} | grep lastUpdateTime').stdout.decode().strip()
        t0 = q()
        toca('Baixar e instalar')
        toca('Download anyway|Baixar mesmo', 4)
        time.sleep(6)
        foto('0c')
        toca('Open|OPEN|Abrir', 4)
        time.sleep(4)
        foto('0d')
        toca('Continue|CONTINUE', 1)
        toca('Settings|SETTINGS', 3)
        time.sleep(2)
        toca('Allow from this source', 3)
        A('shell', 'input', 'keyevent', 'BACK')
        time.sleep(4)
        foto('0e')
        toca('Update|UPDATE', 4)
        time.sleep(10)
        foto('0f')
        print('antes', t0, '| depois', q(), flush=True)
    A('shell', 'am', 'force-stop', 'com.android.chrome')
