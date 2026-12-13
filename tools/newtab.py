import json,sys,time
from websocket import create_connection
import urllib.request
CDP="127.0.0.1:9224"
v=json.loads(urllib.request.urlopen(f"http://{CDP}/json/version").read())
ws=create_connection(v["webSocketDebuggerUrl"],origin=f"http://{CDP}",timeout=20)
ws.send(json.dumps({"id":1,"method":"Target.createTarget","params":{"url":sys.argv[1],"background":True,"newWindow":False}}))
while True:
    r=json.loads(ws.recv())
    if r.get("id")==1: print(r["result"]["targetId"]); break
