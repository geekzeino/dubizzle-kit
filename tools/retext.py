import sys,json;sys.path.insert(0,'/tmp/dbz-tools')
from cdpid import T
H=open('/tmp/dbz-tools/helpers.js').read()
k,tid=sys.argv[1:3]; it=json.load(open('/tmp/dbz-tools/items.json'))[k]
t=T(tid)
print(k,t.ev(H+f"""\n(()=>{{__setVal(document.querySelector('input[name=title]'),{json.dumps(it['title'])});__setVal(document.querySelector('textarea[name=description]'),{json.dumps(it['desc'])});document.body.click();return JSON.stringify(document.body.innerText.match(/\\d+\\/(70|4096)\\b/g))+' '+document.querySelector('input[name=title]').value.slice(0,25)}})()"""))
