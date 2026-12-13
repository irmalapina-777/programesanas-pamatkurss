"""
Cīņas aprēķins: cik HP paliek pēc uzbrukuma.
"""

speletaja_vards = "Anna"
ienaidnieka_hp = 100
uzbrukuma_jauda = 25

# Ienaidnieks zaudē tik HP, cik spēcīgs ir uzbrukums
atlikums = ienaidnieka_hp - uzbrukuma_jauda

print(f"{speletaja_vards} uzbrūk! Ienaidniekam palika {atlikums} HP.")
