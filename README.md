# Programmēšana - pamatkurss.
Autors: **Irma Lapiņa**
## Kā palaist

- Atvērt projektu VS Code

- Palaist kodu terminālī
## Licence

Projekts ir licencēts ar MIT licenci
## Secinājums
.md fails nav parasts teksta fails, jo tas izmanto Markdown kodu, lai vizuāli noformētu tekstu.

### 2.1 Ievade un datu tipi
- Funkcija input() vienmēr atgriež tekstu (str), tāpēc skaitļiem jāizmanto int() vai float().
- Ja a = "5", tad a + a izdrukā "55", jo teksti tiek savienoti kopā, nevis saskaitīti matemātiski.
- Ievadot "desmit" pie int() vai "1,5" pie float(), rodas ValueError.
- Python skaitļos kā atdalītāju vajag punktu, nevis komatu jo komats nav paredzēts decimāldaļai.
  
### 2.2 Interaktivitāte un konvertācija
- input() vienmēr atgriež tekstu (str). Bez int() ievade 5 un 5 dod "55", bet ar int() — 10.
- int() pārvērš veselu skaitli, bet float() — daļskaitli ar punktu (.).
- Pie HP = 0 rezultāts ir 0.0, pie HP = -50 programma neapstājas, bet negatīvs HP spēlē nav loģisks.
- Tukša ievade (Enter) un abc pie float() izraisa ValueError.
- Bīstamākā ievade ir tukša ievade (Enter), jo to visvieglāk izdarīt nejauši.
