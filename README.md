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
### 2.3 Matemātika un f-strings
- // atgriež veselo dalījuma daļu (17 // 5 dod 3), bet % — atlikumu (17 % 5 dod 2).
- ** ir kāpināšana (2 ** 3 dod 8).
- f"..." ļauj ievietot mainīgos un izteiksmes figūriekavās {}, bet :.1f noapaļo daļskaitli līdz vienam ciparam aiz punkta (3.3333333333333335 kļūst par 3.3).
- Ja pirms pēdiņām nav burta f, figūriekavas tiek izdrukātas kā parasts teksts.
- Ja somā ietilpst 0 mantu, rodas ZeroDivisionError, jo ar nulli dalīt nevar.
### 2.4 Koda stils
- Mainīgajiem jāizmanto snake_case un skaidri nosaukumi, lai cits cilvēks uzreiz saprastu, kas tajos glabājas.
- Labs mainīgā vārds ir svarīgāks par komentāru, jo pats kods kļūst lasāmāks.
- Komentāriem jāskaidro kāpēc kas tiek darīts, nevis jāatkārto jau redzamais kods.
- PEP 8 stils (atstarpes ap operatoriem, tukšas rindas starp daļām un docstring """...""" sākumā) padara kodu sakārtotu un vieglāk lasāmu.
  
  ## Skaitļu duelītis
Palaišana: python uzdevumi/26.py

Formula: pamata_punkti = speks ** 2, punkti = pamata_punkti * veiksme, zvaigznes = pamata_punkti // 10, atlikums = pamata_punkti % 10

Darba vieta: strādāju pie galda ar ērtu apgaismojumu un datoru, izmantojot GitHub repozitoriju programmesanas-pamatkurss zarā main
  
  ### 2.5 Plānošana un pseidokods
- Pirms koda rakstīšanas ir vērts sadalīt spēles loģiku numurētos soļos (ievade, apstrāde, izvade), lai katrā solī būtu viena skaidra darbība
- Mainīgo tabula ar datu tipiem (str, int, float) un to avotiem (input() vai aprēķins) palīdz izvairīties no tipu kļūdām un svārstīgiem nosaukumiem
- Formulas pārbaude ar roku (mazs, vidējs un liels komplekts) un salīdzināšana ar kodu ļauj pārliecināties, ka aprēķini dod loģiskus rezultātus un sakrīt ar gaidīto
- Atsevišķs plāna fails (uzdevumi/25_plans.md) un testa kods (uzdevumi/25.py) saglabā gan ieceri, gan pārbaudi pārskatāmā veidā

   
