# 1. uzdevums: int() ap input()
# Bez int() pie ievades 5 un 5 print(a + b) izdrukā "55" (tekstu savienošana).
# Ar int() pie ievades 5 un 5 print(a + b) izdrukā 10 (veselu skaitļu saskaitīšana).
a = int(input("Pirmais skaitlis: "))
b = int(input("Otrais skaitlis: "))
print(a + b)

# 2. uzdevums: Varoņa lapa ar trim ievadēm
vards = input("Vārds: ")
hp = int(input("Dzīvības punkti: "))
jauda = float(input("Uzbrukuma jauda: "))

bojajums = hp * jauda

print("Vārds:", vards)
print("HP:", hp)
print("Bojājums:", bojajums)
