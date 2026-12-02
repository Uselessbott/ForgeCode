import subprocess,time,os,xml.etree.ElementTree as ET,re
out='docs/verification/screens'
def cap(name):
    p=os.path.join(out,name)
    with open(p,'wb') as f: subprocess.run(['adb','exec-out','screencap','-p'],stdout=f,check=True)
    print(name,os.path.getsize(p))
def dump(name):
    subprocess.run(['adb','shell','uiautomator','dump','/sdcard/ui.xml'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    subprocess.run(['adb','pull','/sdcard/ui.xml',f'docs/verification/{name}'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    try: return ET.parse(f'docs/verification/{name}').getroot()
    except: time.sleep(1); subprocess.run(['adb','shell','uiautomator','dump','/sdcard/ui.xml'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); subprocess.run(['adb','pull','/sdcard/ui.xml',f'docs/verification/{name}'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); return ET.parse(f'docs/verification/{name}').getroot()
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

r=dump('ui_now.xml')
for t,x,y,b in texts(r):
    if t in ['Linux','[Linux]','Bionic','[Bionic]','Terminal','[Terminal]','+']: print(t,b)
# switch to linux
for t,x,y,b in texts(r):
    if t=='Linux':
        tap(x,y); time.sleep(2); print('linux'); break
r=dump('ui_now2.xml')
for t,x,y,b in texts(r):
    if t=='+': tap(x,y); time.sleep(4); print('plus'); break
cap('17_linux_shell_selected.png')
tap(540,1900); time.sleep(0.5)
txt('ls%s/'); key(66); time.sleep(8)
cap('18_linux_ls_root.png')
