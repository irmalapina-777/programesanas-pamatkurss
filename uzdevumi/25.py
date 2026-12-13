# 1. Pajautāt varoņa vārdu.
# 2. Pajautāt uzbrukuma spēku (vesels skaitlis).
# 3. Pajautāt veiksmes koeficientu (daļskaitlis).
# 4. Izrēķināt pamata punktus: spēks kvadrātā.
# 5. Izrēķināt punktus: pamata punkti reiz veiksme.
# 6. Izrēķināt zvaigznes: cik pilnu desmitu ir pamata punktos.
# 7. Izrēķināt atlikumu: cik pamata punktu paliek pāri.
# 8. Parādīt varoņa vārdu un punktus.
# 9. Parādīt zvaigznes un atlikumu.

speletaja_vards = "Varis"
speks = 7
veiksme = 1.5

pamata_punkti = speks ** 2
punkti = pamata_punkti * veiksme
zvaigznes = pamata_punkti // 10
atlikums = pamata_punkti % 10

print(f"{speletaja_vards}: pamata_punkti = {pamata_punkti}, punkti = {punkti}")
print(f"zvaigznes = {zvaigznes}, atlikums = {atlikums}")
