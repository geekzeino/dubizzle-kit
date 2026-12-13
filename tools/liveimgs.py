import sys,time,json;sys.path.insert(0,'/tmp/dbz-tools')
from cdpid import T
k,tid,adid=sys.argv[1:4]; t=T(tid)
t("Page.navigate",{"url":f"https://www.dubizzle.com.eg/en/ad/x-ID{adid}.html"}); time.sleep(9)
s=t.ev("""JSON.stringify({u:location.href,ld:[...document.querySelectorAll('script[type="application/ld+json"]')].map(x=>x.textContent).join(' ').match(/https:[^"]+?\\.(jpe?g|webp)/g)||[],imgs:[...document.querySelectorAll('img')].map(i=>i.src).filter(s=>/images\\.dubizzle|olx/.test(s))})""")
d=json.loads(s); urls=sorted(set(d['ld']))
print(json.dumps({"k":k,"u":d['u'][-40:],"ld":urls,"imgs":sorted(set(d['imgs']))[:12]}))
