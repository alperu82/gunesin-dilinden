import json,collections,glob,sys
K=json.load(open("kanji_tum.json")); C=json.load(open("cizim_jp.json"))
cizili=set(C["resim"])
for f in glob.glob("cizim_parti_*.json"):
    try: cizili|=set(json.load(open(f))["resim"])
    except: pass
for f in glob.glob("sahne_parti_*.json"):
    try: cizili|=set(json.load(open(f))["sahne"])
    except: pass
for f in glob.glob("cizim_is_*.json"): cizili|={x["kanji"] for x in json.load(open(f))}
cocuk=collections.Counter(e for k in K for e in k.get("kokler",[]))
kok=[k for k in K if not k.get("kokler") and k["kanji"] not in cizili]
kok.sort(key=lambda k:(-cocuk[k["kanji"]],int(k["id"][1:])))
n=sys.argv[1]
out=[{"kanji":k["kanji"],"anlam":k["anlam"],"dal_sayisi":cocuk[k["kanji"]],"grup":k["grup"]} for k in kok[:40]]
json.dump(out,open(f"cizim_is_{n}.json","w"),ensure_ascii=False)
print(len(kok),"kalan;",n,":",''.join(o["kanji"] for o in out))
