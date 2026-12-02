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

# Overflow menu
tap(969,193); time.sleep(1)
cap('11_overflow_menu.png')
r=dump('ui_overflow.xml')
opts=[]
for t,x,y,b in texts(r):
    if t in ['Git','Linux','Network','Build / Run','Refresh files']: opts.append((t,x,y,b))
print(opts)
# Tap Git
for t,x,y,b in opts:
    if t=='Git': tap(x,y); break
time.sleep(3); cap('12_git_screen.png')
r=dump('ui_git.xml')
for t,x,y,b in texts(r):
    if 'Init' in t or 'Stage' in t or 'Commit' in t or 'Untracked' in t or 'Repository' in t or 'INVALID' in t or 'not a git' in t.lower():
        print('g',t.encode('ascii','backslashreplace').decode()[:80],b)
# Init if needed
for t,x,y,b in texts(r):
    if t=='Init repo':
        tap(x,y); time.sleep(2); cap('13_git_init.png'); break
r=dump('ui_git2.xml')
for t,x,y,b in texts(r):
    if 'Stage all'==t or 'Untracked' in t: print('g2',t,b)
for t,x,y,b in texts(r):
    if t=='Stage all': tap(x,y); time.sleep(1); break
r=dump('ui_git3.xml')
# find commit message field area and commit button
for t,x,y,b in texts(r):
    if t in ['Commit staged','Message','Commit']: print('g3',t,b)
# scroll up to find commit controls
subprocess.run(['adb','shell','input','swipe','540','1800','540','900','400']); time.sleep(1)
r=dump('ui_git4.xml')
for t,x,y,b in texts(r):
    if t in ['Commit staged','Message','Commit','QA commit']: print('g4',t.encode('ascii','backslashreplace').decode(),b)
# tap message field
for t,x,y,b in texts(r):
    if t=='Message' or 'EditText' in str(b):
        pass
# heuristic: tap message input
tap(540,560); time.sleep(0.3)
for _ in range(40): key(67)
txt('QA%scommit'); time.sleep(0.5)
cap('14b_commit_message.png')
# tap commit staged
r=dump('ui_git5.xml')
for t,x,y,b in texts(r):
    if t=='Commit staged':
        tap(x,y); print('tapped commit'); break
time.sleep(3); cap('15_git_committed.png')
r=dump('ui_git6.xml')
for t,x,y,b in texts(r):
    if 'Committed' in t or 'QA commit' in t or 'clean' in t.lower() or 'Staged (0)'==t or 'Unstaged (0)'==t or 'Untracked (0)'==t:
        print('done',t.encode('ascii','backslashreplace').decode()[:120],b)
