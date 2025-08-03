class Uczen:
    def __init__(self, imie_i_nazwisko, klasa):
        self.imie_i_nazwisko = imie_i_nazwisko
        self.klasa = klasa
    def __str__(self):
        return f"<Uczeń: {self.imie_i_nazwisko}, klasa: {self.klasa}>"
    def __repr__(self) -> str:
        return f"Uczeń: {self.imie_i_nazwisko} {self.klasa}"

class Nauczyciel:
    def __init__(self, imie_i_nazwisko, przedmiot, klasy):
        self.imie_i_nazwisko = imie_i_nazwisko
        self.przedmiot = przedmiot
        self.klasy = klasy

    def __repr__(self) -> str:
        return f"Nauczyciel: {self.imie_i_nazwisko} {self.przedmiot} {self.klasy}"

class Wychowawca:
    def __init__(self, imie_i_nazwisko, klasa):
        self.imie_i_nazwisko = imie_i_nazwisko
        self.klasa = klasa
    def __str__(self):
        return f"Wychowawca: {self.imie_i_nazwisko}, klasa: {self.klasa}"
    def __repr__(self) -> str:
        return f"Wychowawca: {self.imie_i_nazwisko} {self.klasa}"

uczniowie = []
nauczyciele = []
wychowawcy = []

def wczytaj_ucznia():
    imie_i_nazwisko = input("Podaj imię i nazwisko ucznia ")
    klasa = input("Podaj klasę, do której chodzi uczeń ")

    nowy_uczen = Uczen(imie_i_nazwisko, klasa)
    return nowy_uczen

def wczytaj_nauczyciela():
    imie_i_nazwisko = input("Podaj imię i nazwisko nauczyciela ")
    przedmiot = input("Przedmiot: ")
    klasy = []
    while True:
        klasa = input("Podaj klasę, którą prowadzi nauczyciel. Żeby zakończyć zostaw puste pole ")
        if len(klasa) > 0:
            klasy.append(klasa)
        else:
            break
    return Nauczyciel(imie_i_nazwisko, przedmiot, klasy)

def wczytaj_wychowawce():
    imie_i_nazwisko = input("Wprowadź imię i nazwisko wychowawcy ")
    klasa = input("Podaj klasę, której jest wychowawcą ")
    nowy_wychowawca = Wychowawca(imie_i_nazwisko, klasa)
    return nowy_wychowawca

while True:
    akcja = input("Co chcesz zrobić? Utwórz, zarządzaj, koniec ").upper()
    if akcja == "KONIEC":
        break
    elif akcja == "UTWORZ":
        while True:
            akcja_utworz = input("Utwórz: uczeń, nauczyciel, wychowawca ").upper()
            if akcja_utworz == "KONIEC":
                break
            elif akcja_utworz == "NAUCZYCIEL":
                print("Dodaj nauczyciela ")

                nauczyciel = wczytaj_nauczyciela()
                nauczyciele.append(nauczyciel)
                print(nauczyciel)

            elif akcja_utworz == "UCZEN":
                print("Dodaj uczniów ")
                nowy_uczen = wczytaj_ucznia()
                uczniowie.append(nowy_uczen)

            elif akcja_utworz == "WYCHOWAWCA":
                print("Dodaj wychowawcę ")
                nowy_wychowawca = wczytaj_wychowawce()
                wychowawcy.append(nowy_wychowawca)

            else:
                print(f"Nie można utworzyć {akcja_utworz}")

    elif akcja == "ZARZADZAJ":
        while True:
            akcja_zarzadzaj = input("Czym będziesz zarządzać? klasa, uczeń, nauczyciel, wychowawca, koniec ").upper()

            if akcja_zarzadzaj == "KONIEC":
                break

            elif akcja_zarzadzaj == "KLASA":
                print("Pobierz wszystkich uczniów i nauczycieli dla tej klasy")
                wprowadzona_klasa = input("Wprowadź klasę: ")

                print(f"Uczniowie w klasie {wprowadzona_klasa}:")
                for uczen in uczniowie:
                    if uczen.klasa == wprowadzona_klasa:
                        print(uczen)

                print(f"Wychowawca klasy {wprowadzona_klasa}:")
                for wych in wychowawcy:
                    if wych.klasa == wprowadzona_klasa:
                        print(wych)

            elif akcja_zarzadzaj == "UCZEN":
                print("Pobierz dane ucznia i wyświetl jego nauczycieli i przedmioty")
                uczen_pelne = input("Podaj imię i nazwisko ucznia: ")
                for uczen in uczniowie:
                    if uczen.imie_i_nazwisko == uczen_pelne:
                        print(f"Uczeń {uczen.imie_i_nazwisko} jest w klasie: {uczen.klasa}")
                        for nauczyciel in nauczyciele:
                            if uczen.klasa in nauczyciel.klasy:
                                print(nauczyciel)

            elif akcja_zarzadzaj == "NAUCZYCIEL":
                print("Pobierz dane nauczyciela i wyświetl jego klasy")
                imie_i_nazwisko = input("Podaj imię i nazwisko nauczyciela: ")
                znaleziony = False
                for nauczyciel in nauczyciele:
                    if nauczyciel.imie_i_nazwisko == imie_i_nazwisko:
                        znaleziony = True
                        print(f"Nauczyciel {nauczyciel.imie_i_nazwisko} prowadzi klasy: {', '.join(nauczyciel.klasy)}")

                if not znaleziony:
                    print(f"Nie znaleziono nauczyciela o imieniu i nazwisku: {imie_i_nazwisko}")

            elif akcja_zarzadzaj == "WYCHOWAWCA":
                print("Pobierz imię i nazwisko wychowawcy i wypisz uczniów jego klasy")
                imie_i_nazwisko = input("Podaj imię i nazwisko wychowawcy: ")

                znaleziony = False
                for wych in wychowawcy:
                    if wych.imie_i_nazwisko == imie_i_nazwisko:
                        znaleziony = True
                        klasa_wychowawcy = wych.klasa
                        print(f"Wychowawca {wych.imie_i_nazwisko} prowadzi klasę {klasa_wychowawcy}")
                        print("Uczniowie w tej klasie:")
                        for uczen in uczniowie:
                            if uczen.klasa == klasa_wychowawcy:
                                print(f" - {uczen.imie_i_nazwisko}")

                if not znaleziony:
                    print(f"Nie znaleziono wychowawcy o imieniu i nazwisku: {imie_i_nazwisko}")

            else:
                print(f"Nie można wykonać akcji {akcja_zarzadzaj}")
