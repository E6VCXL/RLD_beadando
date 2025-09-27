# Python projekt – Rajzoló alkalmazás

## Hallgató
Név: **RADOVICS LÁSZLÓ DÁVID** (E6VCXL)

## Feladat leírása
Egyszerű grafikus alkalmazás `tkinter` használatával, ahol a felhasználó
megadhat x, y koordinátát, méretet és alakzatot (kör, négyzet, háromszög),
majd a „Rajzol” gomb megnyomásával a vásznon megjelenik az alakzat.
Egérkattintással véletlenszerű alakzat rajzolható a kattintás helyére.
Billentyűparancsok:
- `C`: törli a vásznat,
- `R`: véletlenszerű alakzatot rajzol,
- `I`: bemutatja a `random` modul néhány függvényét.

## Modulok és a modulokban használt függvények
- **Modulok**
  - `tkinter`: `Tk`, `Canvas`, eseménykezelés (`bind`), gombok, szövegkiírás
  - `math`: `sqrt`
- **Bemutatott modul**
  - `random`: `random()`, `randint()`, `choice()`
- **Saját modul**
  - `rld_mod.py`
    - Saját függvény: `rld_format(szöveg)` → formázza az üzenetet monogrammal
    - Saját osztály: `RLDShape` → alakzat adatait tárolja (típus, koordináták, méret)

## Osztály
- `RLDShape`
  - attribútumok: `shape_type`, `x`, `y`, `size`
  - reprezentációs metódus: `__repr__`
