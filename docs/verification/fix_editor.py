import subprocess,os,glob
out='docs/verification/screens'
bad=[]
for p in glob.glob(out+'/*.png'):
    # recapture by reading same name? no - need to retake. Just identify.
    pass
# recapture all existing screenshot names by taking fresh screencaps now? Not accurate. Better: retake key screens via UI flow.
# First, fix editor content
subprocess.run(['adb','shell','input','tap','540','900'])
import time; time.sleep(0.3)
for _ in range(60): subprocess.run(['adb','shell','input','keyevent','67'])
subprocess.run(['adb','shell','input','text','import%sos'])
subprocess.run(['adb','shell','input','keyevent','66'])
subprocess.run(['adb','shell','input','text','print(%22Hello%22)'])
time.sleep(1)
p=os.path.join(out,'07_editor_typed.png')
with open(p,'wb') as f: subprocess.run(['adb','exec-out','screencap','-p'],stdout=f,check=True)
subprocess.run(['adb','shell','input','tap','795','193']); time.sleep(1)
p=os.path.join(out,'07b_saved.png')
with open(p,'wb') as f: subprocess.run(['adb','exec-out','screencap','-p'],stdout=f,check=True)
print('ok')
