"""Tablica z wpisami rozszerzonymi: sposób dostawy (R-2, R-3)."""
import pytest


DOSTAWA = [
    ("100.00", True, "paczkomat", "0.00 zł", "90.00 zł"),
    ("300.00", False, "odbior", "0.00 zł", "300.00 zł"),
    ("50.00", False, "kurier", "15.00 zł", "65.00 zł"),
    ("50.00", False, "paczkomat", "10.00 zł", "60.00 zł"),
    ("50.00", False, "odbior", "0.00 zł", "50.00 zł"),
]


@pytest.mark.parametrize(
    "wartosc, karta, dostawa, koszt, zaplata",
    DOSTAWA,
    ids=["E1", "E2", "E3", "E4", "E5"]
)
def test_dostawa(
    kalkulator, wartosc, karta,
    dostawa, koszt, zaplata
):
    kalkulator.wypelnij(
        wartosc,
        karta,
        dostawa=dostawa
    ).oblicz()

    assert kalkulator.tekst("koszt-dostawy") == koszt

    assert kalkulator.tekst("do-zaplaty") == zaplata