import subprocess,time,os,xml.etree.ElementTree as ET,re
out='docs/verification/screens'
def cap(name):
    p=os.path.join(out,name)
    subprocess.run(f'adb exec-out screencap -p > "{p}"',shell=True,check=True)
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
def swipe(x1,y1,x2,y2,d=400): subprocess.run(['adb','shell','input','swipe',str(x1),str(y1),str(x2),str(y2),str(d)],check=True)

# In QA_Test workspace
# create file
tap(138,1608); time.sleep(1)
r=dump('ui_create_file.xml')
for t,x,y,b in texts(r):
    if t in ['Create file','Name/path','Create','Cancel']: print('cf',t,b)
tap(540,1206); time.sleep(0.3)
for _ in range(20): key(67)
txt('test.py'); time.sleep(0.5)
cap('06_file_created_dialog.png')
tap(812,1434); time.sleep(2)
cap('06_file_created.png')
r=dump('ui_after_file.xml')
for t,x,y,b in texts(r):
    if 'test.py' in t or t in ['Open a file from Files','Save','[Files]']: print('af',t.encode('ascii','backslashreplace').decode(),b)
# open file from Files panel by tapping test.py if visible
for t,x,y,b in texts(r):
    if t.endswith('test.py') or t=='test.py':
        tap(x,y); time.sleep(2); break
else:
    # maybe listed as path
    for t,x,y,b in texts(r):
        if 'test.py' in t and y>1500:
            tap(x,y); time.sleep(2); break
cap('07_editor_open.png')
r=dump('ui_editor.xml')
for t,x,y,b in texts(r):
    if 'test.py' in t or t in ['Save','[Files]','Terminal','Output']: print('ed',t.encode('ascii','backslashreplace').decode(),b)
# type code
tap(540,900); time.sleep(0.5)
# clear
for _ in range(40): key(67)
txt('import%sos'); key(66)
txt('print'); key(40); key(34); txt('Hello'); key(34); key(41)
time.sleep(1)
cap('07_editor_typed.png')
# save
tap(795,193); time.sleep(1.5)
cap('07b_saved.png')
