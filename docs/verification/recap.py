import subprocess, time, os, xml.etree.ElementTree as ET, json
out='docs/verification/screens'
def cap(name):
    p=os.path.join(out,name)
    with open(p,'wb') as f:
        subprocess.run(['adb','exec-out','screencap','-p'], stdout=f, check=True)
    print(name, os.path.getsize(p))
def dump(name):
    subprocess.run(['adb','shell','uiautomator','dump','/sdcard/ui.xml'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    subprocess.run(['adb','pull','/sdcard/ui.xml',f'docs/verification/{name}'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    r=ET.parse(f'docs/verification/{name}').getroot()
    return r
def texts(r):
    return [{'t':n.attrib.get('text',''),'b':n.attrib.get('bounds',''),'c':n.attrib.get('clickable','')} for n in r.iter('node') if n.attrib.get('text')]
def tap(x,y): subprocess.run(['adb','shell','input','tap',str(x),str(y)], check=True)
def text(s): subprocess.run(['adb','shell','input','text',s], check=True)
def key(k): subprocess.run(['adb','shell','input','keyevent',str(k)], check=True)

# start home
subprocess.run(['adb','shell','am','force-stop','dev.forgebox.app'])
subprocess.run(['adb','shell','am','start','-n','dev.forgebox.app/.MainActivity'])
time.sleep(3)
cap('01_home.png')
r=dump('ui_home.xml')
print(json.dumps(texts(r)[:20]))
