import sys,time,json
sys.path.insert(0,'/tmp/dbz-tools')
from cdpid import T
H=open('/tmp/dbz-tools/helpers.js').read()
tid,fid,val=sys.argv[1:4]
t=T(tid)
ev=lambda js:t.ev(H+"\n"+js)
ev(f"(()=>{{const e=document.getElementById({json.dumps(fid)});e.click();e.focus();}})()"); time.sleep(1.5)
if val=='?':
    print(ev("(()=>{const x=document.body.innerText;return x.slice(x.indexOf('/20'),x.indexOf('Ad title')).replace(/\\n/g,'|')})()")); ev("document.body.click()"); sys.exit()
print(ev(f"(()=>{{const el=__byText({json.dumps(val)});if(!el)return 'NOTFOUND';el.click();return 'ok'}})()")); time.sleep(1)
ev("document.body.click()"); time.sleep(0.5)
print(fid,'=',ev(f"document.getElementById({json.dumps(fid)}).value"))
