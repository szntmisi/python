konyvek = []
with open ("doga2.txt","r",encoding='UTF-8') as fin :
    fin.readline()
    for sor in fin:
        seged_lista = sor.strip().split(";")
        konyvek.append({
            "konyvcim": seged_lista[0],
            "szerzo": seged_lista[1],
            'oldalszam': int(seged_lista[2])         
        })

print(konyvek)

#2
print(f"{len(konyvek)} db könyv vagy nyílvántartva.")

#3
osszeg = 0
db = 0
for konyv in konyvek:
    if konyv["szerzo"] == "J.K Rowling":
        osszeg += konyv["oldalszam"]
        db += 1

print(f"{osszeg / db} a J.K Rowling könyveinek átlag oldalszáma")

#4 
van = False
sorszam = -1
for kony in konyvek:
    sorszam +=1
    if konyv["szerzo"] == "Jiles Veina":
        van = True
        break
if van:
    print(f"Van és a címe : {konyvek[sorszam['konyvcime']]}")
else:
    print("Nincs")

#5 rendezd oldalszám szerint a könyvcímeket
for i in range(len(konyvek)-1):
    for j in range(i + 1,len(konyvek)):
        if konyvek[i]['oldalszam'] > konyvek[j]['oldalszam']:
            konyvek[i], konyvek[j] = konyvek[j], konyvek[i]

print(konyvek)