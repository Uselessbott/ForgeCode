import subprocess,time,os,xml.etree.ElementTree as ET,json,shlex
out='docs/verification/screens'
def cap(name):
    p=os.path.join(out,name)
    cmd=f'adb exec-out screencap -p > "{p}"'
    subprocess.run(cmd,shell=True,check=True)
    print(name,os.path.getsize(p))
def dump(name):
    subprocess.run(['adb','shell','uiautomator','dump','/sdcard/ui.xml'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    subprocess.run(['adb','pull','/sdcard/ui.xml',f'docs/verification/{name}'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    return ET.parse(f'docs/verification/{name}').getroot()
def find(r,text=None,clazz=None):
    for n in r.iter('node'):
        if text and n.attrib.get('text')!=text: continue
        if clazz and n.attrib.get('class')!=clazz: continue
        b=n.attrib.get('bounds')
        import re; m=re.findall(r'\d+',b)
        x=(int(m[0])+int(m[2]))//2; y=(int(m[1])+int(m[3]))//2
        return x,y,n.attrib
    return None
def tap(x,y): subprocess.run(['adb','shell','input','tap',str(x),str(y)],check=True)
def key(k): subprocess.run(['adb','shell','input','keyevent',str(k)],check=True)
def txt(s): subprocess.run(['adb','shell','input','text',s],check=True)

# Home already captured
cap('01_home.png')
# open QA_Test
tap(189,985); time.sleep(3); cap('05_project_opened.png')
r=dump('ui_proj.xml')
print('proj', [n.attrib.get('text') for n in r.iter('node') if n.attrib.get('text')][:15])
