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

# scroll down on git to show working tree clean/status
subprocess.run(['adb','shell','input','swipe','540','1600','540','600','400']); time.sleep(1)
r=dump('ui_git_status.xml')
for t,x,y,b in texts(r):
    if any(k in t.lower() for k in ['staged','unstaged','untracked','clean','committed','qa commit']):
        print(t.encode('ascii','backslashreplace').decode()[:120],b)
cap('15_git_committed.png')
# back to workspace
tap(123,108); time.sleep(2)
cap('16_back_to_workspace.png')
# open terminal
tap(343,1437); time.sleep(2)
cap('17_terminal_reopen.png')
# select Linux
r=dump('ui_term.xml')
for t,x,y,b in texts(r):
    if t in ['Linux','[Linux]','Bionic','[Bionic]','+']: print('term',t,b)
for t,x,y,b in texts(r):
    if t=='Linux' or t=='[Linux]':
        tap(x,y); print('tapped linux'); time.sleep(2); break
cap('17_linux_shell_selected.png')
# create session if needed
r=dump('ui_term2.xml')
for t,x,y,b in texts(r):
    if t=='+': tap(x,y); time.sleep(3); print('created'); break
# tap terminal input area and run ls /
tap(540,1900); time.sleep(0.5)
txt('ls%s/'); key(66); time.sleep(5)
cap('18_linux_ls_root.png')
