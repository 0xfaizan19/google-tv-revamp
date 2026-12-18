import subprocess,time,re,xml.etree.ElementTree as E
import os
S=['adb','-s',os.environ['ANDROID_SERIAL']]
def sh(*a): return subprocess.run(S+['shell',*a],capture_output=True,text=True).stdout
for i in range(6): sh('input','swipe','1550','400','1550','1000','300'); time.sleep(0.5)
time.sleep(1); st={}
for step in range(8):
    sh('uiautomator','dump','/sdcard/ui.xml'); r=E.fromstring(sh('cat','/sdcard/ui.xml'))
    cy=lambda n:(lambda b:(b[1]+b[3])//2)(list(map(int,re.findall(r'\d+',n.get('bounds')))))
    T=[(n.get('text'),cy(n)) for n in r.iter('node') if n.get('resource-id','').endswith(':id/title') and n.get('text')]
    C=[(n.get('checked'),cy(n)) for n in r.iter('node') if n.get('checkable')=='true']
    for t,y in T:
        m=[c for c,yy in C if abs(yy-y)<40]
        if m and t not in st: st[t]=m[0]
    sh('input','swipe','1550','900','1550','500','400'); time.sleep(1.3)
for k,v in st.items(): print(f'{k}: {"ON" if v=="true" else "off"}')
