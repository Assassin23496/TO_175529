import pytest

from tablica import KOD, NAZWY


MINIMALNA = [
    ("150.00", True, KOD, "15%", "0.00", "127.50"),
    ("300.00", True, "", "10%", "0.00", "270.00"),
    ("400.00", False, KOD, "10%", "0.00", "360.00"),
    ("350.00", False, "", "0%", "0.00", "350.00"),
    ("80.00", False, KOD, "10%", "15.00", "87.00"),
    ("50.00", False, "", "0%", "15.00", "65.00"),
]


@pytest.mark.parametrize(
    NAZWY,
    MINIMALNA,
    ids=["M1", "M2", "M3", "M4", "M5", "M6"]
)
def test_regula_minimalna(
    kalkulator,
    wartosc,
    karta,
    kod,
    rabat,
    dostawa,
    zaplata
):

    kalkulator.wypelnij(
        wartosc, karta, kod
    ).oblicz()

    assert kalkulator.wynik() == (
        rabat,
        f"{dostawa} zł",
        f"{zaplata} zł"
    )