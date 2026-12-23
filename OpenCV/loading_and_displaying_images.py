import argparse
from pathlib import Path

import cv2


def main():
    folder = Path(__file__).resolve().parent
    domyslne_zdjecie = folder / "trees-each-other-forest-covered-by-creeping-mist.jpg"

    parser = argparse.ArgumentParser(description="Ładowanie i wyświetlanie zdjęć w OpenCV")
    parser.add_argument("zdjecie", nargs="?", type=Path, default=domyslne_zdjecie)
    sciezka = parser.parse_args().zdjecie
    
    obraz_kolorowy = cv2.imread(str(sciezka), cv2.IMREAD_COLOR)
    if obraz_kolorowy is None:
        raise SystemExit(f"Błąd: nie można wczytać obrazu z pliku {sciezka}")
    print(f"Wczytano obraz: {sciezka.name}")

    bledna_sciezka = folder / "nieistniejacy_plik.jpg"
    wynik = cv2.imread(str(bledna_sciezka))
    if wynik is None:
        print(f"Błędna ścieżka ({bledna_sciezka.name}): cv2.imread zwróciło None.")

    wysokosc, szerokosc, kanaly = obraz_kolorowy.shape
    print(f"Rozmiar zdjęcia: {szerokosc} × {wysokosc} px")
    print(f"Liczba kanałów w kolorze: {kanaly} (BGR)")

    obraz_szary = cv2.imread(str(sciezka), cv2.IMREAD_GRAYSCALE)
    if obraz_szary is None:
        raise SystemExit(f"Błąd: nie można wczytać obrazu w skali szarości z pliku {sciezka}")
    print(f"Liczba kanałów w skali szarości: 1 (kształt tablicy: {obraz_szary.shape})")

    plik_wynikowy = sciezka.with_name(f"{sciezka.stem}_szary.png")
    if not cv2.imwrite(str(plik_wynikowy), obraz_szary):
        raise SystemExit(f"Błąd: nie można zapisać obrazu do pliku {plik_wynikowy}")
    print(f"Zapisano obraz w skali szarości: {plik_wynikowy}")

    obrazy = (
        ("Obraz kolorowy", obraz_kolorowy),
        ("Obraz w skali szarosci", obraz_szary),
    )
    try:
        for numer, (nazwa, obraz) in enumerate(obrazy):
            cv2.namedWindow(nazwa, cv2.WINDOW_NORMAL)
            cv2.imshow(nazwa, obraz)
            cv2.resizeWindow(nazwa, 480, 320)
            cv2.moveWindow(nazwa, 30 + numer * 510, 60)

        print("Każde okno możesz zamknąć osobno przyciskiem X.")
        while any(cv2.getWindowProperty(nazwa, cv2.WND_PROP_VISIBLE) >= 1 for nazwa, _ in obrazy):
            cv2.waitKey(30)  
    finally:
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
