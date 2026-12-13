import json,sys,time,urllib.request
sys.path.insert(0,'/tmp/dbz-tools')
from websocket import create_connection
CDP="127.0.0.1:9224"
class T:
    def __init__(s,tid):
        s.ws=create_connection(f"ws://{CDP}/devtools/page/{tid}",origin=f"http://{CDP}",timeout=60); s.i=0
    def __call__(s,m,p=None,timeout=60):
        s.i+=1; s.ws.send(json.dumps({"id":s.i,"method":m,"params":p or {}}))
        dl=time.time()+timeout
        while time.time()<dl:
            r=json.loads(s.ws.recv())
            if r.get("id")==s.i: return r
        raise RuntimeError("timeout "+m)
    def ev(s,js,timeout=60):
        r=s("Runtime.evaluate",{"expression":js,"returnByValue":True,"awaitPromise":True},timeout)
        res=r.get("result",{})
        if "exceptionDetails" in res: return "EXC: "+json.dumps(res["exceptionDetails"])[:600]
        return res.get("result",{}).get("value")
if __name__=="__main__":
    t=T(sys.argv[1]); h=open('/tmp/dbz-tools/helpers.js').read(); print(t.ev(h+"\n"+sys.stdin.read()))
