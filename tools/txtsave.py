import sys,time,json;sys.path.insert(0,'/tmp/dbz-tools')
from cdpid import T
k,tid,ad=sys.argv[1:4]; t=T(tid); it=json.load(open('/tmp/dbz-tools/items.json'))[k]; H=open('/tmp/dbz-tools/helpers.js').read()
t("Page.navigate",{"url":f"https://www.dubizzle.com.eg/en/edit/{ad}?action=edit"})
for i in range(30):
    time.sleep(2)
    if t.ev("!!document.querySelector('textarea[name=description]') && document.querySelectorAll('button[aria-label=\"Remove image\"]').length>0"): break
time.sleep(2)
print(k,'set',t.ev(H+f"""\n(()=>{{__setVal(document.querySelector('textarea[name=description]'),{json.dumps(it['desc'])});document.body.click();return document.querySelector('textarea[name=description]').value.includes('مدينتي')}})()"""))
time.sleep(1)
print(k,'save',t.ev("(()=>{const b=[...document.querySelectorAll('button')].find(b=>/^(Continue|Post now|Save)/.test(b.innerText.trim()));if(!b)return 'NOBTN';b.click();return b.innerText})()"))
for i in range(30):
    time.sleep(3)
    u=t.ev("location.href")
    if '/edit/' not in u: break
print(k,'final','success' in u, u[-60:])
