



ekwipunek = {"Miecz": 0,"Mikstura": 0, "zloto":100}
sklep={"Miotacz":20, "Stringi":40, "Farba_do_wlosow":10, "Mikstura": 10, "Miecz":20, "Plecak_turystyczny":50, "Torba_podrozna":100}
max_waga = 30
import random
def usuwanie_zerowych():
    i=0
    for item in list(ekwipunek.keys()):
        if ekwipunek[item]==0:
            del ekwipunek[item]
        i+=1
usuwanie_zerowych()
def oblicz_wage_przedmiotu(nazwa):
    if "Plecak" in nazwa or "Torba" in nazwa:
        return 0
    waga = sklep[nazwa] // 4
    return waga
      
def oblicz_aktualna_wage():
    calkowita_waga = 0
    for item in ekwipunek:
        if item != "zloto" and "Plecak" not in item and "Torba" not in item:
            calkowita_waga += oblicz_wage_przedmiotu(item) * ekwipunek[item]
            
    return calkowita_waga
      
def pokazanie():
    i = 0
    print("\n--- TWÓJ EKWIPUNEK ---")
    calkowita_waga = oblicz_aktualna_wage()
    print(f"Obciążenie: {calkowita_waga} / {max_waga} kg")
    for item in ekwipunek:
        print(f"{i + 1} .{item} o ilości: {ekwipunek[item]}")
        i += 1
    print("------------------------")
        
def dodanie():
    while(1):
        global max_waga
        print("------------------------------------------------------")
        print("\n sklep - co chcesz kupic, 1001-by zakonczyc zakupy")
        print("------------------------------------------------------")
        i = 1
        sklep_lista = list(sklep.keys())
        for item in sklep:
                print(f"{i}. {item} koszt: {sklep[item]}")
                i+=1
        calkowita_waga = oblicz_aktualna_wage()

        try:
            wybor = int(input("Wybierz numer przedmiotu: "))
        except ValueError:
            print("To nie jest poprawny numer!")
            continue
        if wybor == 1001:
            print("Wychodzisz ze sklepu.")
            break

        if 1 <= wybor <= len(sklep_lista):
            nazwa_przedmiotu = sklep_lista[wybor - 1]
            koszt = sklep[nazwa_przedmiotu]

            if oblicz_aktualna_wage()+oblicz_wage_przedmiotu(sklep_lista[wybor - 1]) <= max_waga:
                if ekwipunek["zloto"] >= koszt:
                    ekwipunek["zloto"] -= koszt
                    ekwipunek[nazwa_przedmiotu] = ekwipunek.get(nazwa_przedmiotu, 0) + 1
                    if nazwa_przedmiotu == "Plecak_turystyczny":
                        max_waga = 50
                    elif nazwa_przedmiotu == "Torba_podrozna":
                        max_waga = 100
                    print(f"Kupiono: {nazwa_przedmiotu}! Zapłacono {koszt} złota.")
                else:
                    print("Masz za mało złota, panie...")
        else:
            print("Nie ma takiego przedmiotu w sklepie.")


def sprzedanie():
    while(1):
        nagrody = {}
        for item in sklep:
            nagrody[item] = sklep[item] // 2
        ekwipunek_lista = list(ekwipunek.keys())
        pokazanie()
        try:
            wybor = int(input("Co chcesz użyć? - napisz nazwę, 1001 - by zakonczyc uzywanie: "))
        except ValueError:
            print("To nie jest poprawny numer!")
            continue
        if wybor == 1001:
            print("Wychodzisz z menu używania/sprzedaży.")
            break
        if 1 <= wybor <= len(ekwipunek_lista):
            nazwa = ekwipunek_lista[wybor - 1]
            if nazwa in nagrody:
                if nagrody[nazwa] >= 1:
                    ekwipunek[nazwa] -=1
                    ekwipunek["zloto"] += nagrody[nazwa]
            if ekwipunek[nazwa] <= 0:
                    del ekwipunek[nazwa]
                    print(f"Przedmiot {nazwa} całkowicie się wyczerpał i zniknął z ekwipunku.")
        else:
            print ("zly numer, sproboj ponownie")
            continue

def zarabiamie():
    print("\n--- MISJE / ZARABIANIE ---")
    print("1. Rąbanie drewna (Zarobisz 20 złota)")
    print("2. Ochrona karawany (Zarobisz 30 złota)")
    print("3. Wróć do menu")
    usuwanie_zerowych()
    try:
        wybor = int(input("Wybierz numer: "))
    except ValueError:
        print("To nie jest poprawny numer!")
    
    if wybor == 1:
        ekwipunek["zloto"] += 20
        print(f"Zarobiłeś 20 złota!")
    elif wybor == 2:
        ekwipunek["zloto"] += 30
        print(f"Zarobiłeś 30 złota!")
    elif wybor == 3:
        return
    else:
        return

    ekwipunek_lista = list(ekwipunek.keys())
    if len(ekwipunek_lista) > 1:
        while True:
            i = random.randint(0, len(ekwipunek_lista)-1)
            przedmiot =  ekwipunek_lista[i]
            
            if przedmiot != "zloto" or "Plecak_turystyczny" in przedmiot or "Torba_podrozna" in przedmiot:
                ekwipunek[przedmiot] -= 1
                print(f"Podczas pracy zgubiłeś: {przedmiot}!")
                
                if ekwipunek[przedmiot] <= 0:
                    del ekwipunek[przedmiot]
                break
    else:
        print("Nie masz Narzędzi, nie zrobisz misji..")

              
def sprawdzemie():
    while(1):

        szukany = input("Jaki przedmiot chcesz sprawdzić?(wpisz nazwe przedmiotu): (1001-by zakonczyc) \n").capitalize()
        if szukany == "1001":
            print("zakonczylees sprawdzamie!")
            break
        if szukany in ekwipunek:
            print(f" Posiadasz przedmiot: {szukany}. Ilość: {ekwipunek[szukany]}, koszt w sklepie nówki to :{sklep[szukany]} zlota")
        else:
            print(f" Nie masz przedmiotu:  {szukany} w ekwipunku.")
  
def przegrana():
    suma = 0

    for item in ekwipunek:
        if item != "zloto":
            suma += ekwipunek[item]

    if suma == 0 and ekwipunek["zloto"] < min(sklep.values()):
        print("\nPRZEGRAŁEŚ! Nie masz niczego i nie stać Cię na nic w sklepie!")
        return True

    return False
def rozgrywka():
    while(1):
        usuwanie_zerowych()
        if przegrana():
            break

        print("menu")
        print("\n1. Pokaż przedmioty")
        print("2. Dodaj przedmiot")
        print("3. Użyj przedmiotu")
        print("4. Misje-zarabuanie")
        print("5. Sprawdź przedmiot")
        print("6. Wyjdź")


        try:
            wybor = int(input("Wybierz numer przedmiotu: "))
        except ValueError:
            print("To nie jest poprawny numer!")
            continue
        if wybor==1:
            pokazanie()
        elif wybor==2:
            dodanie()
        elif wybor==3:
            sprzedanie()
        elif wybor==4:
            zarabiamie()
        elif wybor==5:
            sprawdzemie()
        elif wybor==6:
            break
          
rozgrywka()

