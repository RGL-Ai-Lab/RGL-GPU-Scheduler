import json,math,sys
def choose(heads,resident,now,active=False):
    if type(active) is not bool or not isinstance(heads,list) or type(now) not in (int,float) or not math.isfinite(now):raise ValueError("invalid input")
    if active:return {"head":None,"reason":"BUSY"}
    seen=set()
    for h in heads:
        if not isinstance(h,dict) or not isinstance(h.get("source"),str) or h["source"] in seen or not isinstance(h.get("id"),str) or type(h.get("created")) not in (int,float) or not math.isfinite(h["created"]) or not 0<h["created"]<=now or h.get("model") is not None and not isinstance(h["model"],str):raise ValueError("invalid head")
        seen.add(h["source"])
    q=sorted(heads,key=lambda h:(h["created"],h["source"],h["id"]))
    if not q:return {"head":None,"reason":"EMPTY"}
    first=q[0];reason="FIFO";winner=first
    if now-first["created"]>=30:reason="FIFO_AGED"
    elif first.get("model") and resident and first["model"]!=resident:
        for h in q[1:]:
            if h["created"]-first["created"]>8 or not h.get("model"):break
            if h["model"]==resident:winner=h;reason="RESIDENT_AFFINITY";break
    return {"head":winner,"reason":reason}
if __name__=="__main__":
    with open(sys.argv[1]) as f:d=json.load(f)
    print(json.dumps(choose(**d),indent=2))
