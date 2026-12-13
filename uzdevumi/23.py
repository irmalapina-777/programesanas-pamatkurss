# 1. uzdevums: //, % un **
print(17 / 5)   # 3.4 (parastā dalīšana)
print(17 // 5)  # 3 (veselā daļa)
print(17 % 5)   # 2 (atlikums)
print(2 ** 3)   # 8 (kāpināšana)

# Mans komentārs: 17 dalīts ar 5 ir 3 pilnas reizes un 2 pāri.

# 2. uzdevums: Inventāra kalkulators
mantas = int(input("Cik mantu ir? "))
somas_ietilpiba = int(input("Cik mantu ietilpst somā? "))

pilnas = mantas // somas_ietilpiba
pari = mantas % somas_ietilpiba

# 3. uzdevums: f-string un noapaļošana {:.1f}
print(f"Vajag {pilnas} somas un {pari} mantas paliks pāri.")

videji = mantas / somas_ietilpiba
print(f"Vidēji {videji:.1f} somas")

# Secinājums par 3. uzdevumu: {:.1f} noapaļo daļskaitli līdz vienam ciparam aiz punkta.
