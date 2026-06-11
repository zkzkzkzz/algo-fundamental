# kapital = 5000
# leverage = 25
# kurs = 1.15
# pozicija = 100000
# pips_promena = 5
from collections import namedtuple

def konvertuj_pips_u_decimalu(pips_promena: int):
    pips_decimala = float(pips_promena) * 0.0001
    return pips_decimala

# namedtuple radi citljivosti, bez hardkodovanja indeksa
PLRezultat = namedtuple('PLRezultat', ['pl_kvotna', 'pl_bazna'])

def izracunaj_pl(pozicija: int, pips_promena: int, kurs: float, bazna_valuta: str, kvotna_valuta: str):

    pips_u_decimali = konvertuj_pips_u_decimalu(pips_promena)
    novi_kurs = round(kurs + pips_u_decimali, 4)
    pl_kvotna = pozicija * pips_u_decimali

    pl_bazna = pl_kvotna / novi_kurs

    tip = "Profit" if pl_kvotna >= 0 else "Gubitak"

    print(f"{tip} u kvotnoj valuti {kvotna_valuta}: {pl_kvotna}")
    print(f"{tip} u baznoj valuti {bazna_valuta}: {pl_bazna}")

    return PLRezultat(pl_kvotna, pl_bazna)

def izracunaj_procenat_pl(pl_bazna: float, kapital: int):
    procenat_pl = pl_bazna / kapital * 100

    print(f" Procenat baznog dobitka/gubitka u odnosu na kapital: {procenat_pl:.2f}%")
    return procenat_pl


# slucajevi nisu stavljeni u for petlju zbog vise menjajucih parametara

# pozicija 100K, rast 5 pips
pl = izracunaj_pl(100000, 5, 1.15, "EUR", "USD")
izracunaj_procenat_pl(pl.pl_bazna, 5000)

# pozicija 100K, pad 10 pips
pl2 = izracunaj_pl(100000, -10, 1.15, "EUR", "USD")
izracunaj_procenat_pl(pl2.pl_bazna, 5000)

# pozicija 200K, rast 5 pips
pl3 = izracunaj_pl(200000, 5, 1.15, "EUR", "USD")
izracunaj_procenat_pl(pl3.pl_bazna, 5000)