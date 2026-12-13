# 1. uzdevums: Datu tipi un type()
a = "5"
b = 5
c = 5.5

print(type(a))
print(type(b))
print(type(c))

# Komentārs ar saviem vārdiem:
# a ir str (teksts pēdiņās), b ir int (vesels skaitlis), c ir float (daļskaitlis ar punktu).

# Minējums: domāju, ka a + a būs "55" (tekstu savienošana), nevis 10.
print(a + a)
# 2. uzdevums: Varoņa punktu rēķinātājs
vards = input("Ievadi varoņa vārdu:lācis ")
punkti = int(input("Ievadi bāzes punktus:desmit "))
reizinatajs = float(input("Ievadi reizinātāju: "))

kopa = punkti * reizinatajs
print(vards, "ieguva", kopa, "punktus")
