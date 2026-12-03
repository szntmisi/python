# 1. feladat: Adatok beolvasása a JSON fájlból
# 2. feladat: Benzines autók számlálása
# 3. feladat: Benzines autók átlagára
# 4. feladat: Szélsőérték-kiválasztás (legerősebb elektromos autó)
# 5. feladat: 2021 utániak kiválogatása és írása az 

#1
import json
autok = []
with open("./Adatok/autok.json","r",encoding="utf-8") as fin:
    autok=json.load(fin)

#2
benzines_autok = []
for auto in autok["benzines"]:
    benzines_autok.append(autok["benzines"])
print(f"{len(benzines_autok)}db a benzines autok száma")

#3
ar = []
for autok in autok["benzines"]:
    ar.append(autok["ar_millio_ft"])
print(f"a benzines autok átlag ára : {sum(ar)/len(ar)} Millio Ft")

#for auto in autok["benzines"]:

#4
max_elektromos_le = None
i = 0
j = 1
for auto in autok["elektromos"]:
    if autok["teljesitmeny_le"][i] > autok["teljesitmeny_le"][j]:
        autok["teljesitmeny_le"][1] = autok["teljesitmeny_le"][1]
    else:
        autok["teljesitmeny_le"][i] = autok["teljesitmeny_le"][j]

#5
"""
ujabb_autok = []
for auto in autok:
    if autok["evjarat"] < 2021:
with open (".Adatok/ujabb_autok.json","w",encoding="utf-8")as fout:
    ujjab_autok = json.dump(fout)
"""