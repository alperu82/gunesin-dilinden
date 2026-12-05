"""Kanji partilerini tek listede birleştirir ve J numarası verir.
Sıra: pilot (J001–J030), dal (J031–J072), kok2 (J073–J102), sonra yeni partiler aşağıdaki sırayla.
Onaylı J numaraları değişmez; yeni partiler (A…, B…, C…) sona eklenir.
Çıktı: kanji_tum.json
"""
import json, os, sys

PARTILER = ["kanji_pilot.json", "kanji_dal.json", "kanji_kok2.json",
            "kanji_kok3.json", "kanji_dal2a.json", "kanji_dal2b.json"] + sorted(
    __import__("glob").glob("kanji_p[0-9][0-9][0-9].json"))


def main():
    tum, gor = [], set()
    for f in PARTILER:
        if not os.path.exists(f):
            continue
        try:
            D = json.load(open(f))
            for k in D:
                assert sum(b[2] for b in k["kutular"]) == 1
                assert len(k["ezber"]) <= 42 and len(k.get("dayanak") or "") <= 22
                assert all(len(b[1]) <= 11 for b in k["kutular"])
        except Exception as e:
            print("dosya atlandı (yarım ya da geçersiz):", f, type(e).__name__); continue
        for k in D:
            if k["kanji"] in gor:
                continue
            gor.add(k["kanji"]); tum.append(k)
    son = max((int(k["id"][1:]) for k in tum if k["id"].startswith("J")), default=0)
    for k in tum:
        if not k["id"].startswith("J"):
            son += 1; k["id"] = f"J{son:03d}"
    ids = [k["id"] for k in tum]
    assert len(ids) == len(set(ids)), "yinelenen id"
    for k in tum:
        assert sum(b[2] for b in k["kutular"]) == 1, k["kanji"]
        assert len(k["ezber"]) <= 42 and len(k.get("dayanak") or "") <= 22, k["kanji"]
        assert all(len(b[1]) <= 11 for b in k["kutular"]), k["kanji"]
    json.dump(tum, open("kanji_tum.json", "w"), ensure_ascii=False, indent=1)
    print(len(tum), "kart →", "kanji_tum.json")


if __name__ == "__main__":
    main()
