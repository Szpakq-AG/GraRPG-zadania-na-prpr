def dodaj(a, b):
    return a + b


def odejmij(a, b):
    return a - b


def pomnoz(a, b):
    return a * b


def podziel( a, b):
    if b ==  0:
        print("Blad: dzielenie  przez zero")
        raise SystemExit
    return a /  b

def rozbij(tekst):
    lista = []
    liczba = ""
    poprzedni = None

    for z in tekst:
        if z == " ":
            continue

        minus_liczby = False
        if z == "-":
            if liczba == "":
                if poprzedni is None or poprzedni in ("+", "-", "*", "/", "("):
                    minus_liczby = True

        if z.isdigit() or z == "." or minus_liczby:
            liczba += z
            poprzedni = "liczba"
            continue

        if liczba != "":
            if "." in liczba:
                lista.append(float(liczba))
            else:
                lista.append(int(liczba))
            liczba = ""

        if z in ("+",   "-",  "*", "/",  "(", ")"):
            lista.append(z)
            poprzedni = z
        else:
            print("Blad: zly znak")
            raise SystemExit

    if liczba != "":
        if "." in liczba:
            lista.append(float(liczba))
        else:
            lista.append(int(liczba))
    print(lista)
    return lista

def do_onp(lista):
    onp = []
    tymcz = []
    waga = {"+": 1,  "-": 1, "*": 2 , "/":  2}

    for elem in lista:
        if type(elem ) == int or type( elem) ==  float:
            onp.append(elem)
        elif elem == "(":
            tymcz.append( elem)
        elif elem == ")":
            znaleziono = False
            while len(tymcz ) > 0:
                zdjety = tymcz.po()
                if zdjety  == "(":
                    znaleziono = True
                    break
                onp.append(zdjety)
            if not znaleziono:
                print("Bald: zle nawiasy")
                raise SystemExit
        elif  elem in waga:
            while len(tymcz ) >  0 and tymcz [ -1] != "(" and waga[tymcz[-1]] >= waga[elem]:
                onp.append( tymcz.pop())
            tymcz.append( elem)
        else:
            print("Blad: zle wyrazenie " )
            raise SystemExit

    while len(tymcz) > 0:
        zdjety = tymcz.pop()
        if zdjety == "(":
            print("Blad: zle nawiasy")
            raise SystemExit
        onp.append(zdjety)

    return onp

def policz(onp):
    stos = [ ]

    for x in  onp:
        if type(x )  == int  or type(x) == float:
            stos.append( x)
        else:
            if len(stos)  < 2:
                print("Blad:   zle wyrazenie")
                raise  SystemExit
            b =  stos.pop()
            a = stos.pop( )
            if x == "+":
                stos.append(dodaj(a,  b))
            elif x == "-":
                stos.append( odejmij(a, b))
            elif x == "*":
                stos.append(pomnoz(a, b))
            elif x == "/":
                stos.append(podziel (a, b))

    if len(stos) != 1:
        print("Blad: zle wyrazenie")
        raise SystemExit

    wynik = stos[0]
    if type(wynik) == float and wynik.is_integer():
        wynik = int(wynik)
    return wynik


def main():
    tekst = input("Podaj wyrzenie: ")
    lista = rozbij( tekst)
    onp = do_onp(lista )
    wynik = policz(onp)
    print("ONP:", " ", onp)
    print("Wynik:", wynik)


main()