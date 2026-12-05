import json,glob,sys
K=json.load(open("kanji_tum.json"))
yap=set()
for f in glob.glob("sahne_parti_*.json"):
    try: yap|=set(json.load(open(f)).get("sahne",{}))
    except: pass
for f in glob.glob("sahne_is_*.json"): yap|={x["kanji"] for x in json.load(open(f))}
L=[k for k in sorted(K,key=lambda k:int(k["id"][1:])) if k.get("kokler") and k["kanji"] not in yap]
n=sys.argv[1]; out=[{"kanji":k["kanji"],"anlam":k["anlam"],"parca":k.get("parca"),"kokler":k["kokler"],"ezber":k["ezber"]} for k in L[:40]]
json.dump(out,open(f"sahne_is_{n}.json","w"),ensure_ascii=False)
print(len(L),"sahne bekliyor;",n,":",''.join(o["kanji"] for o in out))
