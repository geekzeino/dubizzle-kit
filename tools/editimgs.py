import sys,time,json;sys.path.insert(0,'/tmp/dbz-tools')
from cdpid import T
tid,ad=sys.argv[1:3]; t=T(tid)
t("Page.navigate",{"url":f"https://www.dubizzle.com.eg/en/edit/{ad}?action=edit"})
for i in range(20):
    time.sleep(2)
    s=json.loads(t.ev("JSON.stringify([...document.querySelectorAll('img')].map(i=>i.src).filter(s=>/amazonaws|olx|dubizzle/.test(s)&&!/logo|icon|svg/.test(s)))"))
    if s: break
time.sleep(2)
print("\n".join(json.loads(t.ev("JSON.stringify([...document.querySelectorAll('img')].map(i=>i.src).filter(s=>/amazonaws|olx|dubizzle/.test(s)&&!/logo|icon|svg/.test(s)))"))))
