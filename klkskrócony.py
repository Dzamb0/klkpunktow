import os
import sys

if "PROMPT" not in os.environ and len(sys.argv) == 1:
    os.system(f'start cmd /K "python {os.path.abspath(__file__)} 2"')
    sys.exit()
###################################################################

oceny = {6 : 18, 5 : 17, 4 : 14, 3: 8, 2: 2}
punktyPolski = oceny.get(int(input("Ocena z Polskiego")))
punktyMatma = oceny.get(int(input("Ocena z matmy")))
punktyAng = oceny.get(int(input("Ocena z angielskiego")))
punktyDod = oceny.get(int(input("Oceny z czegoś innego")))

koncowo1 = punktyPolski + punktyMatma + punktyAng + punktyDod

Pasek = {"TAK" : 7, "NIE" : 0}
Pasek = Pasek.get(input("Masz pasek? TAK/NIE"))
koncowo1 += Pasek

egzamin01 = int(input("Ile masz procent z egzaminu z polskiego?"))
egzamin01 = egzamin01 * 0.35
egzamin02 = int(input("Ile masz procent z matmy?"))
egzamin02 = egzamin02 * 0.35
egzamin03 = int(input("Ile masz procent z angielskiego?"))
egzamin03 = egzamin03 * 0.30
sumaEgzaminow = egzamin01 + egzamin02 + egzamin03
koncowo1 += sumaEgzaminow

konkursy = int(input("Inne dodaj sobie lub nie jeśli nie (0-10)"))
koncowo1 += konkursy
print(koncowo1, "punktów")