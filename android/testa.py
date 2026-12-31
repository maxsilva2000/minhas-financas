import subprocess as S,re,time,sys
A=lambda *a:S.run(['adb',*a],capture_output=True)
def foto(n):open(f'saida/{n}.png','wb').write(A('exec-out','screencap','-p').stdout)
def arvore():
    A('shell','uiautomator','dump','/sdcard/u.xml');return A('exec-out','cat','/sdcard/u.xml').stdout.decode(errors='ignore')
def toca(t,n=6):
    for _ in range(n):
        x=arvore()
        for m in re.finditer(r'<node [^>]*>',x):
            g=m[0]
            if re.search(r'(text|content-desc)="[^"]*'+t,g):
                b=list(map(int,re.findall(r'\d+',re.search(r'bounds="([^"]+)"',g)[1])))
                if b[2]>b[0] and b[3]>b[1]:
                    A('shell','input','tap',str((b[0]+b[2])//2),str((b[1]+b[3])//2));print('tocou',t,b,flush=True);time.sleep(3);return True
        time.sleep(2)
    print('NAO ACHOU',t,flush=True);foto('falha_'+re.sub(r'\W','',t));return False
print(A('install','-r','saida/teste.apk').stdout)
A('shell','cmd','uimode','night','yes');A('logcat','-c')
A('shell','am','start','-W','-n','br.maximus.financas/.MainActivity');time.sleep(25)
for k in '740000':toca(f'^?{k}"'.replace('^?',''))
foto('1');toca('Continuar');toca('Pular');foto('2');toca('Ajustes');foto('3')
A('shell','input','swipe','540','1700','540','500','300');time.sleep(2)
toca('Salvar uma c');foto('4');toca('SAVE|Save|SALVAR');time.sleep(2);foto('5')
print('arquivo:',A('shell','ls -la /sdcard/Download /sdcard/Documents').stdout.decode())
print(A('shell','cat /sdcard/Download/*.json').stdout.decode()[:400])
A('shell','pm','clear','br.maximus.financas');A('shell','am','start','-W','-n','br.maximus.financas/.MainActivity');time.sleep(12)
toca('tenho uma c');foto('6');toca('minhas-financas');time.sleep(3);foto('7')
A('shell','am','force-stop','br.maximus.financas');A('shell','am','start','-W','-n','br.maximus.financas/.MainActivity');time.sleep(8);foto('8')
A('shell','input','keyevent','HOME');A('shell','input','swipe','540','1900','540','600','200');time.sleep(3);foto('9')
print(A('logcat','-d','-s','AndroidRuntime:E').stdout.decode()[-1500:])
