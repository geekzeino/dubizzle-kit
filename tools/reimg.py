import sys,time,json,subprocess;sys.path.insert(0,'/tmp/dbz-tools')
from cdpid import T
key,tid=sys.argv[1:3]; t=T(tid)
TEXT=sys.argv[3] if len(sys.argv)>3 else None
cnt=lambda: t.ev("(document.body.innerText.match(/(\\d+)\\/20/)||[])[1]")
for _ in range(25):
    n=t.ev("document.querySelectorAll('button[aria-label=\"Remove image\"]').length")
    if not n: break
    t.ev("document.querySelector('button[aria-label=\"Remove image\"]').click()"); time.sleep(1.2)
print(key,'after remove',cnt())
D=f"/home/zeino/Pictures/dubizzle-2026-12-13/{key}"
files=subprocess.run(['ssh','host','--',f'ls {D}/*.jpg'],capture_output=True,text=True).stdout.split()
root=t("DOM.getDocument",{"depth":-1,"pierce":True})["result"]["root"]["nodeId"]
nid=t("DOM.querySelector",{"nodeId":root,"selector":"input[type=file][name=photos]"})["result"]["nodeId"]
print('upload',t("DOM.setFileInputFiles",{"nodeId":nid,"files":files}).get('error'),len(files))
for i in range(60):
    time.sleep(3)
    s=json.loads(t.ev("JSON.stringify({c:(document.body.innerText.match(/(\\d+)\\/20/)||[])[1],err:document.body.innerText.includes('Upload error'),blob:[...document.querySelectorAll('img')].filter(i=>i.src.startsWith('blob:')).length,srcs:[...document.querySelectorAll('img')].filter(i=>/amazonaws|olx/.test(i.src)).map(i=>i.src)})"))
    if s['err'] or (s['c']==str(len(files)) and s['blob']==0): break
print(key,'count',s['c'],'err',s['err'],'blob',s['blob'],'unique',len(set(s['srcs'])),'of',len(s['srcs']))
if s['err'] or s['blob'] or s['c']!=str(len(files)) or len(set(s['srcs']))!=len(files):
    print('NOT SAVING'); sys.exit(1)
if TEXT:
    it=json.load(open('/tmp/dbz-tools/items.json'))[TEXT]
    H=open('/tmp/dbz-tools/helpers.js').read()
    print('text',t.ev(H+f"""\n(()=>{{__setVal(document.querySelector('input[name=title]'),{json.dumps(it['title'])});__setVal(document.querySelector('textarea[name=description]'),{json.dumps(it['desc'])});__setVal(document.querySelector('input[name=price]'),'{it['price']}');document.body.click();return document.querySelector('input[name=price]').value+' '+document.querySelector('input[name=title]').value.slice(0,20)}})()"""))
    time.sleep(1)
print('save',t.ev("(()=>{const b=[...document.querySelectorAll('button')].find(b=>/^(Continue|Post now|Save)/.test(b.innerText.trim()));if(!b)return 'NOBTN';b.click();return b.innerText})()"))
for i in range(30):
    time.sleep(3)
    u=t.ev("location.href")
    if '/edit/' not in u: break
print(key,'final',u, t.ev("document.body.innerText.slice(0,300).replace(/\\n/g,' | ')"))
