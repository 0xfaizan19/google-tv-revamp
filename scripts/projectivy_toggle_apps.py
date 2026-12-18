import subprocess,time,re,sys,xml.etree.ElementTree as E
import os
S=['adb','-s',os.environ['ANDROID_SERIAL']]
def sh(*a): return subprocess.run(S+['shell',*a],capture_output=True,text=True).stdout
cy=lambda n:(lambda b:(b[1]+b[3])//2)(list(map(int,re.findall(r'\d+',n.get('bounds')))))
def rows():
    sh('uiautomator','dump','/sdcard/ui.xml'); r=E.fromstring(sh('cat','/sdcard/ui.xml'))
    T={n.get('text'):cy(n) for n in r.iter('node') if n.get('resource-id','').endswith(':id/title') and n.get('text') and n.get('bounds').startswith('[14')}
    C=[(n.get('checked'),cy(n)) for n in r.iter('node') if n.get('checkable')=='true']
    return {t:(y,next((c for c,yy in C if abs(yy-y)<40),None)) for t,y in T.items()}
def stable():
    a=rows()
    while True:
        time.sleep(0.8); b=rows()
        if a==b: return b
        a=b
for i in range(6): sh('input','swipe','1550','400','1550','1000','300'); time.sleep(0.4)
targets=dict(a.split('=') for a in sys.argv[1:])  # name=true/false desired checked
for step in range(10):
    R=stable()
    for t,want in targets.items():
        if t in R and 260<R[t][0]<1020 and R[t][1] is not None and R[t][1]!=want:
            sh('input','tap','1750',str(R[t][0])); time.sleep(1.2); R2=stable()
            print(t,'->',R2.get(t,(0,'?'))[1])
            R=R2
    if all(t in R and R[t][1]==w for t,w in targets.items() if t in R) and step>0 and set(targets)<=set(R): break
    sh('input','swipe','1550','900','1550','600','500')
