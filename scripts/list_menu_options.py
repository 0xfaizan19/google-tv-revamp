import subprocess,time,re,xml.etree.ElementTree as E
import os
S=['adb','-s',os.environ['ANDROID_SERIAL']]
def sh(*a): return subprocess.run(S+['shell',*a],capture_output=True,text=True).stdout
seen=[]
for i in range(16): sh('input','keyevent','KEYCODE_DPAD_UP'); time.sleep(0.15)
time.sleep(0.8)
for step in range(30):
    sh('uiautomator','dump','/sdcard/ui.xml'); r=E.fromstring(sh('cat','/sdcard/ui.xml'))
    for n in r.iter('node'):
        rid=n.get('resource-id','')
        if ('item_title' in rid or 'item_description' in rid) and n.get('text'):
            t=('   ' if 'description' in rid else '')+n.get('text')
            if t not in seen: seen.append(t)
    sh('input','keyevent','KEYCODE_DPAD_DOWN'); time.sleep(0.35)
print('\n'.join(seen))
