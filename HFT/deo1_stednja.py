# ulog = 200 EUR svaki mesec
# stednja 3%
# obaveznice 5%
# berza 8%
# trajanje 20 god

def izracunaj_buducu_vrednost(uplata: int, godine: int, god_kamata: int):
    meseci = godine * 12
    mesecna_kamata = god_kamata / 1200
    faktor_rasta = (1 + mesecna_kamata) ** meseci
    fv = uplata * (faktor_rasta - 1)/ mesecna_kamata

    return fv

# Parametri
UPLATA = 200
GODINE = 20
KAMATE = [3,5,8]
VALUTA = "EUR"

def izracunaj_najbolju_investiciju(uplata: int, godine: int, kamate: list, valuta: str):
    rezultati = {}

    # Cuva razlicite vrednosti
    for kamata in kamate:
        fv = izracunaj_buducu_vrednost(uplata, godine, kamata)
        print(f"{kamata}%: {fv:.2f} {valuta}")
        rezultati[kamata] = fv

    return max(rezultati.items(), key=lambda item: item[1])


najbolja_kamata = izracunaj_najbolju_investiciju(UPLATA, GODINE , KAMATE, VALUTA)
print(najbolja_kamata)
