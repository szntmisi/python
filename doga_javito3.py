# 1. feladat: Adatok beolvasása a JSON fájlból
import json
autok = {}
with open ("./Adatok/autok.json","r",encoding="utf-8") as fin:
    autok = json.load(fin)
# 2. feladat: Benzines autók számlálása
print(f" {len(autok["benzines"])} db benzines auto van")
# 3. feladat: Benzines autók átlagára
ar = 0
for auto in autok["benzines"]:
    ar += auto["ar_millio_ft"]

print(f"a benzines autok átlagára: {ar / len(autok["benzines"])}")
# 4. feladat: Szélsőérték-kiválasztás (legerősebb elektromos autó)
elektromosak = autok["elektromos"]
max_i = 0
for i in range(len(elektromosak)):
    if elektromosak[i]["teljesitmeny_le"] > elektromosak[max_i]["teljesitmeny_le"]:
        max_i = i
print(f"{elektromosak[max_i]['marka']} {elektromosak[max_i]['tipus']} a legerősebb elektromos autó")
# 5. feladat: 2021 utániak kiválogatása és írása az
ujabb = []
for auto in autok["benzines"]:
    if auto["evjarat"] > 2021:
        ujabb.append(auto)
for auto in autok["elektromos"]:
    if auto["evjarat"] > 2021:
        ujabb.append(auto)

with open ("ujabb_autok.json", "w", encoding='utf-8')as fout:
    json.dump(ujabb,fout,ensure_ascii=False,indent=4)