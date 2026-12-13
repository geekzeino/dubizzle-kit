import sys,time,json
sys.path.insert(0,'/tmp/dbz-tools')
from cdpid import T
H=open('/tmp/dbz-tools/helpers.js').read()
k,tid=sys.argv[1:3]
t=T(tid); ev=lambda js:t.ev(H+"\n"+js)
ev("(()=>{const e=document.getElementById('City');e.click();e.focus();})()"); time.sleep(1.5)
r=ev("(()=>{const el=__byText('Madinaty');if(!el)return 'NOTFOUND';el.click();return 'ok'})()"); time.sleep(1)
ev("document.body.click()"); time.sleep(0.5)
d=ev("""(()=>{const ta=document.querySelector('textarea[name=description]');const v=ta.value.replace('Pickup in Cairo','Pickup in Madinaty, Cairo');if(v!==ta.value)__setVal(ta,v);return ta.value.includes('Madinaty')})()""")
print(k,r,'City=',ev("document.getElementById('City').value"),'desc',d)
