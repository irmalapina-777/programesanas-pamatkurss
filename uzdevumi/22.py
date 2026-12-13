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
# 3. uzdevums: Robežgadījumi
# - HP = 0: programma strādā un bojājums ir 0.0.
# - HP = -50: programma strādā (piem., pie jaudas 1.2 bojājums ir -60.0), bet negatīvs HP spēlē nav loģisks.
# - Tukša ievade (Enter): izraisa ValueError (nevar pārvērst tukšu tekstu par int vai float).
# - Jauda = abc: izraisa ValueError (nevar pārvērst "abc" par float).
# Bīstamākā ir tukša ievade (Enter), jo to var nospiest nejauši, ātri spiežot Enter.
