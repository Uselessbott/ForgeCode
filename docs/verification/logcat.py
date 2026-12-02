import subprocess,os,glob
# logcat
with open('docs/verification/logcat_errors.txt','w',encoding='utf-8') as f:
    r=subprocess.run(['adb','logcat','-d','-v','brief','*:E'],capture_output=True,text=True,encoding='utf-8',errors='ignore')
    for line in r.stdout.splitlines():
        if any(k in line for k in ['FATAL','AndroidRuntime','dev.forgebox','forgebox']):
            f.write(line+'\n')
# if empty, write note
if os.path.getsize('docs/verification/logcat_errors.txt')==0:
    with open('docs/verification/logcat_errors.txt','w',encoding='utf-8') as f:
        f.write('No lines matching FATAL/AndroidRuntime/dev.forgebox/forgebox in logcat -d -v brief *:E\n')
print('logcat',os.path.getsize('docs/verification/logcat_errors.txt'))
# remove bad pngs
from PIL import Image
for p in glob.glob('docs/verification/screens/*.png'):
    try: Image.open(p).verify()
    except Exception:
        os.remove(p); print('removed',os.path.basename(p))
print('screens',len(glob.glob('docs/verification/screens/*.png')))
