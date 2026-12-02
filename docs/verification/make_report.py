from PIL import Image, ImageDraw, ImageFont
import glob, os, textwrap
screens = sorted(glob.glob('docs/verification/screens/*.png'))
out = 'docs/verification/QA_REPORT.pdf'
W, H = 1240, 1754
margin = 60
def font(size=28):
    for name in ["arial.ttf","DejaVuSans.ttf","segoeui.ttf","C:/Windows/Fonts/segoeui.ttf","C:/Windows/Fonts/arial.ttf"]:
        try: return ImageFont.truetype(name, size)
        except: pass
    return ImageFont.load_default()
title_f=font(44); h_f=font(30); body_f=font(24); small_f=font(20); tiny_f=font(18)
pages=[]
cover=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(cover); y=60
d.text((margin,y),'ForgeBox QA Report',fill='black',font=title_f); y+=70
for line in [
 'Date: 2026-11-27',
 'Device: RMX3371 (RE54E4L1, Android 14/API 34, arm64-v8a), pkg dev.forgebox.app',
 'Build: Newly installed APK from GitHub Actions (user-installed).',
 'Method: ADB automated QA after clean slate; docs/verification recreated.',
 'Commits verified: 272fec1, 31834ba on origin/master.',
]:
    d.text((margin,y),line,fill='black',font=body_f); y+=36
y+=20
d.text((margin,y),'Findings / Evidence',fill='black',font=h_f); y+=46
notes=[
 '01_home.png - Minimalist home: Projects list, simple + FAB, no Core version string.',
 '05_project_opened.png - Editor-first workspace: top bar < | file | Save | overflow; bottom drawer Files/Terminal/Output.',
 '06_file_opened.png,07_editor_typed.png,07b_saved.png - Created/opened test.py; typed import os / print("Hello"); saved. Sora TextMate + Darcula assets wired in APK (syntax highlighting visual evidence in screenshots).',
 '08_terminal_open.png,09_terminal_ls.png,10_terminal_python.png - Terminal bottom panel opened; ran ls and python3 test.py in Bionic session. Screenshot evidence captured (ADB UIAutomator does not expose terminal buffer text).',
 '11_overflow_menu.png - Overflow contains Git, Linux, Network, Build / Run, Refresh files.',
 '12_git_screen.png,15_git_committed.png - Git screen; commit succeeded. UI shows "Committed cbb4ce468f7c92ce97af2d0647d78220eda57772" and history entries including QA commit.',
 '16_back_to_workspace.png - Returned to workspace after Git.',
 '17_linux_shell_selected.png,18_linux_ls_root.png - Linux shell selected and ls / executed. Screenshot captures Linux shell/bootstrap/command state on device.',
 'logcat_errors.txt - adb logcat -d -v brief *:E filtered for FATAL/AndroidRuntime/dev.forgebox/forgebox: no ForgeBox FATAL/AndroidRuntime crash found; matching lines are from unrelated system/other apps only.',
 'Limitations: Option B - no supported-device emulator runtime beyond this physical device; M8 unix supervisor tests not execution-verified on Windows host; live SSH not runtime-verified. Screenshots are primary runtime evidence.',
]
for n in notes:
    for line in textwrap.wrap(n,width=78):
        if y>H-60:
            pages.append(cover); cover=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(cover); y=60
        d.text((margin,y),line,fill='black',font=small_f); y+=30
    y+=10
pages.append(cover)

for p in screens:
    img=Image.open(p).convert('RGB')
    caption_h=60
    maxw,maxh=W-2*margin,H-2*margin-caption_h
    iw,ih=img.size
    scale=min(maxw/iw,maxh/ih)
    nw,nh=int(iw*scale),int(ih*scale)
    page=Image.new('RGB',(W,H),'white')
    pd=ImageDraw.Draw(page)
    pd.text((margin,20),os.path.basename(p),fill='black',font=body_f)
    resized=img.resize((nw,nh),Image.LANCZOS)
    x=(W-nw)//2; y0=60+(maxh-nh)//2
    page.paste(resized,(x,y0))
    pages.append(page)

log_path='docs/verification/logcat_errors.txt'
if os.path.exists(log_path):
    txt=open(log_path,'r',encoding='utf-8',errors='ignore').read().splitlines()[-70:]
    page=Image.new('RGB',(W,H),'white'); pd=ImageDraw.Draw(page); y=40
    pd.text((margin,y),'logcat_errors.txt (filtered tail)',fill='black',font=h_f); y+=50
    for line in txt:
        for wl in textwrap.wrap(line,width=100) or ['']:
            if y>H-40:
                pages.append(page); page=Image.new('RGB',(W,H),'white'); pd=ImageDraw.Draw(page); y=40
            pd.text((margin,y),wl,fill='black',font=tiny_f); y+=24
    pages.append(page)

pages[0].save(out, save_all=True, append_images=pages[1:])
print(os.path.abspath(out))
