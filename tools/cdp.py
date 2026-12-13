import json, sys, time, urllib.request
from websocket import create_connection
CDP="127.0.0.1:9224"
def tab(match):
    tabs=json.loads(urllib.request.urlopen(f"http://{CDP}/json/list").read())
    return next(t for t in tabs if t["type"]=="page" and match in t["url"])
class C:
    def __init__(s, match):
        t=tab(match); s.ws=create_connection(t["webSocketDebuggerUrl"],origin=f"http://{CDP}",timeout=20); s.i=0
    def __call__(s, m, p=None, timeout=30):
        s.i+=1; s.ws.send(json.dumps({"id":s.i,"method":m,"params":p or {}}))
        dl=time.time()+timeout
        while time.time()<dl:
            r=json.loads(s.ws.recv())
            if r.get("id")==s.i: return r
        raise RuntimeError("timeout "+m)
    def ev(s, js, timeout=30):
        r=s("Runtime.evaluate",{"expression":js,"returnByValue":True,"awaitPromise":True},timeout)
        res=r.get("result",{})
        if "exceptionDetails" in res: return "EXC: "+json.dumps(res["exceptionDetails"])[:800]
        return res.get("result",{}).get("value")
if __name__=="__main__":
    c=C(sys.argv[1]); print(c.ev(sys.stdin.read()))
