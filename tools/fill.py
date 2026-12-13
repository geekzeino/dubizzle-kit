import json,sys,time,subprocess
sys.path.insert(0,'/tmp/dbz-tools')
from cdpid import T
key,tid=sys.argv[1],sys.argv[2]
it=json.load(open('/tmp/dbz-tools/items.json'))[key]
H=open('/tmp/dbz-tools/helpers.js').read()
t=T(tid)
def ev(js,to=60): return t.ev(H+"\n"+js,to)
if '/post/attributes' not in (ev("location.href") or ''):
    t("Page.navigate",{"url":"https://www.dubizzle.com.eg/en/post"}); time.sleep(6)
    for p in it['path']:
        print('click',p,ev(f"__clickText({json.dumps(p)})")); time.sleep(1.5)
    for _ in range(20):
        if '/post/attributes' in ev("location.href"): break
        time.sleep(1)
print('url',ev("location.href"))
# images
D=f"/home/zeino/Pictures/dubizzle-2026-12-13/{key}"
files=subprocess.run(['ssh','host','--',f'ls {D}/*.jpg'],capture_output=True,text=True).stdout.split()
cnt=ev("(()=>{const m=document.body.innerText.match(/(\\d+)\\/20/);return m?m[1]:'?'})()")
if cnt=='0':
    doc=t("DOM.getDocument",{"depth":-1,"pierce":True})
    root=doc["result"]["root"]["nodeId"]
    nid=t("DOM.querySelector",{"nodeId":root,"selector":"input[type=file][name=photos]"})["result"]["nodeId"]
    print('upload',t("DOM.setFileInputFiles",{"nodeId":nid,"files":files}).get('error'))
    for _ in range(60):
        time.sleep(2)
        c=ev("(()=>{const m=document.body.innerText.match(/(\\d+)\\/20/);return m?m[1]:'?'})()")
        busy=ev("document.querySelectorAll('[class*=progress],[class*=loading],[class*=spinner]').length")
        if c==str(len(files)) and not busy: break
    print('images',c,'of',len(files))
js=f"""(async()=>{{const r=[];
r.push(await __clickText('Used'));
const ty={json.dumps(it['type'])};
const tEl=document.getElementById('type');
if(ty&&tEl){{tEl.click();tEl.focus();await __sleep(1000);r.push('type '+await __clickText(ty));}}
__setVal(document.querySelector('input[name=title]'),{json.dumps(it['title'])});
__setVal(document.querySelector('textarea[name=description]'),{json.dumps(it['desc'])});
__setVal(document.querySelector('input[name=price]'),{json.dumps(str(it['price']))});
const neg=document.querySelector('input[name=arranged]');if(neg&&!neg.checked){{neg.click();}}
const l=document.getElementById('Location');if(l&&!l.value){{l.click();l.focus();await __sleep(1200);r.push('loc '+await __clickText('Cairo, Egypt'));}}
document.body.click();await __sleep(800);
const vals=[...document.querySelectorAll('input,textarea')].filter(i=>i.type!='file').map(i=>(i.name||i.id)+'='+(i.type=='checkbox'?i.checked:(i.value||'').slice(0,40)));
return JSON.stringify({{r,vals,errs:[...document.querySelectorAll('[class*=error],[role=alert]')].map(e=>e.innerText).filter(Boolean)}})}})()"""
print(ev(js))
