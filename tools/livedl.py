import sys,time,json,base64,os;sys.path.insert(0,'/tmp/dbz-tools')
from cdpid import T
k,tid,adid=sys.argv[1:4]; t=T(tid)
t("Page.navigate",{"url":f"https://www.dubizzle.com.eg/en/ad/x-ID{adid}.html"}); time.sleep(10)
urls=json.loads(t.ev("""JSON.stringify([...new Set(([...document.querySelectorAll('script[type="application/ld+json"]')].map(x=>x.textContent).join(' ').match(/https:[^"]+?\\.(jpe?g|webp)/g)||[]))])"""))
os.makedirs(f"/tmp/dbzlive3/{k}",exist_ok=True)
for i,u in enumerate(urls):
    r=t.ev(f"""(async()=>{{const r=await fetch({json.dumps(u)});const b=new Uint8Array(await r.arrayBuffer());let s='';for(let i=0;i<b.length;i+=0x8000)s+=String.fromCharCode.apply(null,b.subarray(i,i+0x8000));return btoa(s)}})()""",60)
    open(f"/tmp/dbzlive3/{k}/{i:02d}.webp","wb").write(base64.b64decode(r))
print(k,len(urls))
