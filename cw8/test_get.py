"""Te same reguły bez formularza: adres z parametrami GET."""
import time
from urllib.parse import urlencode

import pytest

from kalkulator import Kalkulator
from konfiguracja import SKLEPTO_URL
from tablica import IDS, NAZWY, TABLICA


def adres(wartosc, karta=False, kod="", dostawa="kurier"):

    parametry = {
        "wartosc": wartosc,
        "kod": kod,
        "dostawa": dostawa,
        "oblicz": "1"
    }

    if karta:
        parametry["karta"] = "1"

    return (
        f"{SKLEPTO_URL}/kalkulator.php?"
        f"{urlencode(parametry)}"
    )


@pytest.mark.parametrize(NAZWY, TABLICA, ids=IDS)
def test_regula_get(
    driver, wartosc, karta, kod,
    rabat, dostawa, zaplata
):
    driver.get(adres(wartosc, karta, kod))

    oczekiwany = (
        rabat,
        f"{dostawa} zł",
        f"{zaplata} zł"
    )

    assert Kalkulator(driver).wynik() == oczekiwany


def test_porownanie_czasu(driver):

    kalk = Kalkulator(driver)

    start = time.perf_counter()
    przez_ui = []

    for wartosc, karta, kod, *_ in TABLICA:

        kalk.otworz().wypelnij(
            wartosc, karta, kod
        ).oblicz()

        przez_ui.append(kalk.wynik())

    czas_ui = time.perf_counter() - start

    start = time.perf_counter()
    przez_get = []

    for wartosc, karta, kod, *_ in TABLICA:

        driver.get(adres(wartosc, karta, kod))

        przez_get.append(kalk.wynik())

    czas_get = time.perf_counter() - start

    print(f"\nUI: {czas_ui:.2f} s")
    print(f"GET: {czas_get:.2f} s")

    if czas_get > 0:
        print(
            f"UI / GET: {czas_ui / czas_get:.2f}"
        )

    assert przez_ui == przez_get