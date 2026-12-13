import sys,time,json;sys.path.insert(0,'/tmp/dbz-tools')
from cdpid import T
k,tid=sys.argv[1:3]; t=T(tid)
r=t.ev("""(()=>{const b=[...document.querySelectorAll('button')].find(b=>b.innerText.trim()=='Post now');if(!b)return 'NOBTN';b.click();return 'clicked'})()""")
print(k,r)
for i in range(40):
    time.sleep(3)
    try:
        s=t.ev("JSON.stringify({u:location.href,t:document.body.innerText.slice(0,700)})")
    except Exception as e:
        print('reconnect',e); time.sleep(3); continue
    d=json.loads(s)
    if '/post/attributes' not in d['u'] or i==39 or 'error' in d['t'].lower():
        print(d['u']); print(d['t'][:700]); break
