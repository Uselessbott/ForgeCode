import subprocess,time,os,xml.etree.ElementTree as ET,re,glob
out='docs/verification/screens'
def cap(name):
    p=os.path.join(out,name)
    with open(p,'wb') as f: subprocess.run(['adb','exec-out','screencap','-p'],stdout=f,check=True)
    print('cap',name,os.path.getsize(p))
def dump(name='ui.xml'):
    subprocess.run(['adb','shell','uiautomator','dump','/sdcard/ui.xml'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    subprocess.run(['adb','pull','/sdcard/ui.xml',f'docs/verification/{name}'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    for _ in range(2):
        try: return ET.parse(f'docs/verification/{name}').getroot()
        except: time.sleep(1)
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

# Go home
subprocess.run(['adb','shell','am','force-stop','dev.forgebox.app'])
subprocess.run(['adb','shell','am','start','-n','dev.forgebox.app/.MainActivity'])
time.sleep(3)
cap('01_home.png')
# open QA_Test
tap(189,985); time.sleep(3)
cap('05_project_opened.png')
# open test.py from files
r=dump()
for t,x,y,b in texts(r):
    if 'test.py' in t:
        tap(x,y); time.sleep(2); print('opened',t); break
cap('06_file_opened.png')
# ensure content
tap(540,700); time.sleep(0.3)
for _ in range(60): key(67)
txt('import%sos'); key(66)
txt('print'); key(40); key(34); txt('Hello'); key(34); key(41)
time.sleep(1)
cap('07_editor_typed.png')
tap(795,193); time.sleep(1.5)
cap('07b_saved.png')
# overflow
tap(969,193); time.sleep(1)
cap('11_overflow_menu.png')
tap(540,900); time.sleep(0.5) # dismiss
# git screen
tap(969,193); time.sleep(1)
r=dump()
for t,x,y,b in texts(r):
    if t=='Git': tap(x,y); break
time.sleep(3); cap('12_git_screen.png')
subprocess.run(['adb','shell','input','swipe','540','1600','540','600','400']); time.sleep(1)
cap('15_git_committed.png')
tap(123,108); time.sleep(2)
cap('16_back_to_workspace.png')
