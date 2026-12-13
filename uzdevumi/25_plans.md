# Skaitļu duelīša plāns

## Ievade
1. Pajautāt varoņa vārdu.
2. Pajautāt uzbrukuma spēku (vesels skaitlis).
3. Pajautāt veiksmes koeficientu (daļskaitlis).

## Apstrāde
4. Izrēķināt pamata punktus: spēks kvadrātā.
5. Izrēķināt punktus: pamata punkti reiz veiksme.
6. Izrēķināt zvaigznes: cik pilnu desmitu ir pamata punktos.
7. Izrēķināt atlikumu: cik pamata punktu paliek pāri.

## Izvade
8. Parādīt varoņa vārdu un punktus.
9. Parādīt zvaigznes un atlikumu.

## Mainīgie

| Mainīgais | Tips | Ko glabā | Avots |
| --- | --- | --- | --- |
| speletaja_vards | str | Varoņa vārds | input() |
| speks | int | Uzbrukuma spēks | input() |
| veiksme | float | Veiksmes koeficients | input() |
| pamata_punkti | int | speks ** 2 | Izrēķināts |
| punkti | float | pamata_punkti * veiksme | Izrēķināts |
| zvaigznes | int | pamata_punkti // 10 | Izrēķināts |
| atlikums | int | pamata_punkti % 10 | Izrēķināts |

## Formula
- pamata_punkti = speks ** 2
- punkti = pamata_punkti * veiksme
- zvaigznes = pamata_punkti // 10
- atlikums = pamata_punkti % 10

## Pārbaude ar roku (3 komplekti)
1. *Mazs* (speks = 3, veiksme = 2.0):
   - pamata_punkti = 3 ** 2 = 9
   - punkti = 9 * 2.0 = 18.0
   - zvaigznes = 9 // 10 = 0
   - atlikums = 9 % 10 = 9
2. *Vidējs* (speks = 7, veiksme = 1.5):
   - pamata_punkti = 7 ** 2 = 49
   - punkti = 49 * 1.5 = 73.5
   - zvaigznes = 49 // 10 = 4
   - atlikums = 49 % 10 = 9
     ## Pārbaude ar roku (3 komplekti)
1. *Mazs* (speks = 3, veiksme = 2.0):
   - pamata_punkti = 3 ** 2 = 9
   - punkti = 9 * 2.0 = 18.0
   - zvaigznes = 9 // 10 = 0
   - atlikums = 9 % 10 = 9
2. *Vidējs* (speks = 7, veiksme = 1.5):
   - pamata_punkti = 7 ** 2 = 49
   - punkti = 49 * 1.5 = 73.5
   - zvaigznes = 49 // 10 = 4
   - atlikums = 49 % 10 = 9
3. *Liels* (speks = 10, veiksme = 1.25):
   - pamata_punkti = 10 ** 2 = 100
   - punkti = 100 * 1.25 = 125.0
   - zvaigznes = 100 // 10 = 10
   - atlikums = 100 % 10 = 0

## Secinājums
Formulu ir vērts pārbaudīt pirms visas programmas rakstīšanas, jo tā uzreiz parāda, vai aprēķini dod loģiskus rezultātus un vai int un float tipi strādā pareizi.
3. *Liels* (speks = 10, veiksme = 1.25):
   - pamata_punkti = 10 ** 2 = 100
   - punkti = 100 * 1.25 = 125.0
   - zvaigznes = 100 // 10 = 10
   - atlikums = 100 % 10 = 0

## Secinājums
Formulu ir vērts pārbaudīt pirms visas programmas rakstīšanas, jo tā uzreiz parāda, vai rezultāti ir loģiski un vai datu tipi (int, float) nesagādā negaidītas kļūdas.

