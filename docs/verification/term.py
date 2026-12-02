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
            res.append((t,(int(b[0])+int(b[2]))//2,(int(b[1])+int(b[3]))//2))
    return res
def tap(x,y): subprocess.run(['adb','shell','input','tap',str(x),str(y)],check=True)
def key(k): subprocess.run(['adb','shell','input','keyevent',str(k)],check=True)
def txt(s): subprocess.run(['adb','shell','input','text',s],check=True)

# open terminal tab
tap(343,2280); time.sleep(2)
cap('08_terminal_open.png')
r=dump('ui_term.xml')
# find + button
plus=None
for t,x,y in texts(r):
    if t=='+': plus=(x,y); print('plus',x,y)
    if t in ['[Terminal]','Terminal','[Linux]','Linux','Bionic','[Bionic]']: print(t,x,y)
if plus: tap(*plus); time.sleep(3)
cap('08b_terminal_session.png')
r=dump('ui_term2.xml')
for t,x,y in texts(r):
    if t in ['[Terminal]','[Linux]','Linux','Bionic','[Bionic]','+']: print('t2',t,x,y)
# type ls in terminal - tap terminal area
tap(540,1900); time.sleep(0.5)
txt('ls'); key(66); time.sleep(2)
cap('09_terminal_ls.png')
txt('python3%stest.py'); key(66); time.sleep(3)
cap('10_terminal_python.png')
