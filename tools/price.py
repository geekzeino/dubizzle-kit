import sys,json;sys.path.insert(0,'/tmp/dbz-tools')
from cdpid import T
H=open('/tmp/dbz-tools/helpers.js').read()
k,tid=sys.argv[1:3]; it=json.load(open('/tmp/dbz-tools/items.json'))[k]
t=T(tid)
print(k,t.ev(H+f"""\n(()=>{{const p=document.querySelector('input[name=price]');__setVal(p,'{it['price']}');document.body.click();return p.value+' neg='+document.querySelector('input[name=arranged]').checked+' city='+document.getElementById('City').value}})()"""))
