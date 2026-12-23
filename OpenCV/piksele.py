import argparse
from pathlib import Path

import cv2


def opis_rgb(piksel):
    niebieski, zielony, czerwony = piksel
    return f"R={czerwony}, G={zielony}, B={niebieski}"


def pobierz_wspolrzedne(szerokosc, wysokosc):
    while True:
        try:
            x = int(input("Podaj x: "))
            y = int(input("Podaj y: "))
        except ValueError:
            print("Podaj liczby całkowite.")
            continue

        if 0 <= x < szerokosc and 0 <= y < wysokosc:
            return x, y

        print(f"Dozwolone zakresy to x od 0 do {szerokosc - 1} i y od 0 do {wysokosc - 1}.")


def pokaz_obrazy(*obrazy):
    try:
        for numer, (nazwa, obraz) in enumerate(obrazy):
            cv2.namedWindow(nazwa, cv2.WINDOW_NORMAL)
            cv2.imshow(nazwa, obraz)
            cv2.resizeWindow(nazwa, 480, 320)
            cv2.moveWindow(nazwa, 30 + numer * 510, 60)

        print("Naciśnij klawisz w oknie obrazu lub zamknij wszystkie okna, aby przejść dalej.")
        while any(cv2.getWindowProperty(nazwa, cv2.WND_PROP_VISIBLE) >= 1 for nazwa, _ in obrazy):
            if cv2.waitKey(30) != -1:
                break
    finally:
        cv2.destroyAllWindows()


def main():
    folder = Path(__file__).resolve().parent
    domyslne_zdjecie = folder / "trees-each-other-forest-covered-by-creeping-mist.jpg"
    parser = argparse.ArgumentParser(description="Odczyt i modyfikacja pikseli w OpenCV")
    parser.add_argument("zdjecie", nargs="?", type=Path, default=domyslne_zdjecie)
    sciezka = parser.parse_args().zdjecie

    obraz = cv2.imread(str(sciezka), cv2.IMREAD_COLOR)
    if obraz is None:
        raise SystemExit(f"Nie można wczytać zdjęcia z pliku {sciezka}.")

    wysokosc, szerokosc = obraz.shape[:2]
    if szerokosc <= 100 or wysokosc <= 100:
        raise SystemExit("Zdjęcie musi mieć co najmniej 101 × 101 px, aby zawierało punkt (100, 100).")

    czerwony = (0, 0, 255)
    czarny = (0, 0, 0)
    niebieski = (255, 0, 0)
    zielony = (0, 255, 0)
    bialy = (255, 255, 255)

    print(f"1. Piksel (0, 0) w lewym górnym rogu: {opis_rgb(obraz[0, 0])}")

    x_rog = szerokosc - 1
    y_rog = wysokosc - 1
    po_zmianie = obraz.copy()
    po_zmianie[y_rog, x_rog] = czerwony
    print(f"\n2. Piksel ({x_rog}, {y_rog}) w prawym dolnym rogu")
    print(f"   Przed: {opis_rgb(obraz[y_rog, x_rog])}")
    print(f"   Po:    {opis_rgb(po_zmianie[y_rog, x_rog])}")
    pokaz_obrazy(("2 - Przed", obraz), ("2 - Po", po_zmianie))

    srodek_x = szerokosc // 2
    srodek_y = wysokosc // 2
    print(f"\n3. Piksel w środku ({srodek_x}, {srodek_y}): {opis_rgb(obraz[srodek_y, srodek_x])}")

    print("\n4. Wybierz piksel do zmiany na czarny.")
    x, y = pobierz_wspolrzedne(szerokosc, wysokosc)
    po_zmianie = obraz.copy()
    po_zmianie[y, x] = czarny
    print(f"   Piksel ({x}, {y}) po zmianie: {opis_rgb(po_zmianie[y, x])}")
    pokaz_obrazy(("4 - Czarny piksel", po_zmianie))

    print("\n5. Lewa górna ćwiartka w kolorze niebieskim.")
    po_zmianie = obraz.copy()
    po_zmianie[:srodek_y, :srodek_x] = niebieski
    pokaz_obrazy(("5 - Niebieska cwiartka", po_zmianie))

    print("\n6. Czerwony kwadrat 100 × 100 px na środku obrazu.")
    po_zmianie = obraz.copy()
    po_zmianie[srodek_y - 50:srodek_y + 50, srodek_x - 50:srodek_x + 50] = czerwony
    pokaz_obrazy(("6 - Czerwony kwadrat", po_zmianie))

    print("\n7. Środkowy fragment po podziale na dziewięć części.")
    fragment = obraz[wysokosc // 3:2 * wysokosc // 3, szerokosc // 3:2 * szerokosc // 3]
    pokaz_obrazy(("7 - Srodkowy fragment", fragment))

    wiersz = 99
    print(f"\n8. Zielony 100. wiersz obrazu (indeks {wiersz}).")
    po_zmianie = obraz.copy()
    po_zmianie[wiersz, :] = zielony
    pokaz_obrazy(("8 - Przed", obraz), ("8 - Po", po_zmianie))

    print("\n9. Biały prostokąt od (50, 50) do (100, 100) włącznie.")
    po_zmianie = obraz.copy()
    po_zmianie[50:101, 50:101] = bialy
    pokaz_obrazy(("9 - Przed", obraz), ("9 - Po", po_zmianie))

    drugi_x = min(200, szerokosc - 1)
    drugi_y = min(200, wysokosc - 1)
    pierwszy = obraz[50, 50]
    drugi = obraz[drugi_y, drugi_x]
    roznice = tuple(abs(int(a) - int(b)) for a, b in zip(pierwszy, drugi))
    print("\n10. Porównanie dwóch pikseli.")
    print(f"    (50, 50): {opis_rgb(pierwszy)}")
    print(f"    ({drugi_x}, {drugi_y}): {opis_rgb(drugi)}")
    print(f"    Różnice bezwzględne: {opis_rgb(roznice)}")

    szary = cv2.cvtColor(obraz, cv2.COLOR_BGR2GRAY)
    _, jasnosc, _, (x, y) = cv2.minMaxLoc(szary)
    print(f"\n11. Najjaśniejszy piksel ({x}, {y}) ma jasność {int(jasnosc)} na 255.")


if __name__ == "__main__":
    main()
