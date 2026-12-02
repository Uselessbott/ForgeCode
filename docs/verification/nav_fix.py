import subprocess,time,os,xml.etree.ElementTree as ET,re
out='docs/verification/screens'
def cap(name):
    p=os.path.join(out,name)
    with open(p,'wb') as f: subprocess.run(['adb','exec-out','screencap','-p'],stdout=f,check=True)
    print(name,os.path.getsize(p))
def dump(name):
    subprocess.run(['adb','shell','uiautomator','dump','/sdcard/ui.xml'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    subprocess.run(['adb','pull','/sdcard/ui.xml',f'docs/verification/{name}'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    return ET.parse(f'docs/verification/{name}').getroot()
def texts(r):
    res=[]
    for n in r.iter('node'):
        t=n.attrib.get('text','')
        if t:
            b=re.findall(r'\d+',n.attrib.get('bounds',''))
            res.append((t,(int(b[0])+int(b[2]))//2,(int(b[1])+int(b[3]))//2,n.attrib.get('bounds')))
    return res
def tap(x,y): subprocess.run(['adb','shell','input','tap',str(x),str(y)],check=True)
def key(k): subprocess.run(['adb','shell','input','keyevent',str(k)],check=True)
def txt(s): subprocess.run(['adb','shell','input','text',s],check=True)

# navigate back until workspace
for _ in range(4):
    r=dump('ui_nav.xml')
    ts=[t for t,_,_,_ in texts(r)]
    if any(t=='[Files]' or t=='Files' or t=='Terminal' or t=='[Terminal]' or t=='Output' for t in ts) and any('test.py' in t or t=='QA_Test' for t in ts):
        print('workspace'); break
    if 'Source Control' in ts:
        tap(123,108); time.sleep(2); print('back git'); continue
    tap(111,193); time.sleep(2); print('back')
cap('16_back_to_workspace.png')
r=dump('ui_ws.xml')
for t,x,y,b in texts(r):
    if t in ['[Files]','Files','[Terminal]','Terminal','Output','test.py','QA_Test','<','Save']:
        print(t.encode('ascii','backslashreplace').decode(),b)
# open Terminal tab
for t,x,y,b in texts(r):
    if t in ['Terminal','[Terminal]']:
        tap(x,y); time.sleep(2); break
cap('08_terminal_open.png')
# Create bionic session and run commands
r=dump('ui_t.xml')
for t,x,y,b in texts(r):
    if t=='+': tap(x,y); time.sleep(3); break
tap(540,1900); time.sleep(0.5)
txt('ls'); key(66); time.sleep(2)
cap('09_terminal_ls.png')
txt('python3%stest.py'); key(66); time.sleep(3)
cap('10_terminal_python.png')
# switch to Linux
r=dump('ui_t2.xml')
for t,x,y,b in texts(r):
    if t=='Linux': tap(x,y); time.sleep(2); print('linux tap'); break
cap('17_linux_shell_selected.png')
r=dump('ui_t3.xml')
for t,x,y,b in texts(r):
    if t=='+': tap(x,y); time.sleep(4); print('linux session'); break
tap(540,1900); time.sleep(0.5)
txt('ls%s/'); key(66); time.sleep(6)
cap('18_linux_ls_root.png')
