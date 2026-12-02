import subprocess,time,os,xml.etree.ElementTree as ET,re,json,sys
out='docs/verification/screens'
os.makedirs(out,exist_ok=True)
def cap(name):
    p=os.path.join(out,name)
    subprocess.run(f'adb exec-out screencap -p > "{p}"',shell=True,check=True)
    return os.path.getsize(p)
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
            res.append((t,int(b[0]),int(b[1]),int(b[2]),int(b[3])))
    return res
def center(bounds):
    b=re.findall(r'\d+',bounds); return (int(b[0])+int(b[2]))//2,(int(b[1])+int(b[3]))//2
def tap(x,y): subprocess.run(['adb','shell','input','tap',str(x),str(y)],check=True)
def key(k): subprocess.run(['adb','shell','input','keyevent',str(k)],check=True)
def text(s): subprocess.run(['adb','shell','input','text',s],check=True)

# ensure on home
subprocess.run(['adb','shell','am','force-stop','dev.forgebox.app'])
subprocess.run(['adb','shell','am','start','-n','dev.forgebox.app/.MainActivity'])
time.sleep(3)
print('01',cap('01_home.png'))
r=dump('ui_home.xml')
for t,*_ in texts(r): 
    if 'QA_Test' in t: print('has_qatest')
# open QA_Test
tap(189,985); time.sleep(3)
print('05',cap('05_project_opened.png'))
r=dump('ui_proj.xml')
for t,x1,y1,x2,y2 in texts(r):
    if t in ['New file','[Files]','Files','Terminal','[Terminal]','Save','<']:
        print('t',t.encode('ascii','backslashreplace').decode(),x1,y1,x2,y2)
