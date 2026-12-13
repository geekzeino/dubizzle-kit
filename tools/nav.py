import sys,time;sys.path.insert(0,'/tmp/dbz-tools')
from cdpid import T
tid,url=sys.argv[1:3]; t=T(tid); t("Page.navigate",{"url":url})
for i in range(30):
    time.sleep(2)
    if t.ev("!!document.querySelector('input[type=file][name=photos]') && !!document.querySelector('textarea[name=description]')"): break
print(tid[:6],t.ev("location.href"),t.ev("document.querySelectorAll('button[aria-label=\"Remove image\"]').length"))
