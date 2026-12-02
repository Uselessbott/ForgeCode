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

# open overflow -> Git
tap(969,193); time.sleep(1)
r=dump('ui_ov2.xml')
for t,x,y,b in texts(r):
    if t=='Git': tap(x,y); print('git'); break
time.sleep(3); cap('12_git_screen.png')
r=dump('ui_git.xml')
for t,x,y,b in texts(r):
    if t in ['Init repo','Stage all','Commit staged','Refresh','Back'] or 'Untracked' in t or 'Staged' in t or 'Committed' in t or 'QA commit' in t:
        print(t.encode('ascii','backslashreplace').decode(),b)
# init if present
for t,x,y,b in texts(r):
    if t=='Init repo': tap(x,y); time.sleep(2); cap('13_git_init.png'); r=dump('ui_git.xml')
# refresh
for t,x,y,b in texts(r):
    if t=='Refresh': tap(x,y); time.sleep(2); r=dump('ui_git.xml'); break
for t,x,y,b in texts(r):
    if t=='Stage all': tap(x,y); time.sleep(2); print('staged'); break
r=dump('ui_git.xml')
# find message and commit
# scroll up
subprocess.run(['adb','shell','input','swipe','540','1700','540','700','400']); time.sleep(1)
r=dump('ui_git.xml')
msg=None; commit=None
for t,x,y,b in texts(r):
    if t=='Message': msg=(x,y,b)
    if t=='Commit staged': commit=(x,y,b)
    if 'QA commit' in t or 'Committed' in t: print('already',t.encode('ascii','backslashreplace').decode()[:80])
print('msg',msg,'commit',commit)
if msg:
    tap(msg[0], msg[1]+40); time.sleep(0.3)
    for _ in range(40): key(67)
    txt('QA%scommit'); time.sleep(0.5)
if commit:
    tap(*commit[:2]); time.sleep(3)
cap('14c_commit_button.png')
r=dump('ui_git.xml')
for t,x,y,b in texts(r):
    if 'Committed' in t or 'QA commit' in t or 'Staged (0)' in t or 'Unstaged (0)' in t or 'Untracked (0)' in t or 'Working tree clean' in t.lower():
        print('res',t.encode('ascii','backslashreplace').decode()[:120])
cap('15_git_committed.png')
