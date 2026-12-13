"""
Lielais skaitļu duelītis.
Autors:Irma Lapiņa, 2026-12-14
Mērķis: pēc varoņa spēka un veiksmes aprēķināt duelī iegūtos punktus, zvaigznes un atlikumu.
"""

# Ievade: input() vienmēr atgriež tekstu, tāpēc skaitļus pārveidojam ar int() un float(), lai varētu rēķināt
vards = input("Ievadi varoņa vārdu (piem., Lācis): ")
speks = int(input("Uzbrukuma spēks (piem., 7): "))
veiksme = float(input("Veiksmes koeficients (piem., 1.5): "))

# Aprēķins: spēks kvadrātā, lai stiprs varonis iegūtu lielāku bāzi, un dalām desmitos zvaigznēm un atlikumam
pamata_punkti = speks ** 2
punkti = pamata_punkti * veiksme
zvaigznes = pamata_punkti // 10
atlikums = pamata_punkti % 10

# Izvade: divas f-virknes ar pārskatāmiem rezultātiem un punktiem ar vienu ciparu aiz komata
print(f"{vards} duelī iegūst {punkti:.1f} punktus!")
print(f"Zvaigznes: {zvaigznes}, pāri palikuši {atlikums} pamata punkti.")
