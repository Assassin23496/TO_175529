"""AWB: próg darmowej dostawy (200,00 zł) i zakres wartości R-4."""
import pytest

KOMUNIKAT = "Wartość zamówienia musi być liczbą z zakresu 0,01–10000,00."


@pytest.mark.parametrize(
    "wartosc, dostawa, zaplata",
    [
        ("199.99", "15.00 zł", "214.99 zł"),
        ("200.00", "0.00 zł", "200.00 zł"),
        ("200.01", "0.00 zł", "200.01 zł"),
        ("199,99", "15.00 zł", "214.99 zł"),
        ("200,00", "0.00 zł", "200.00 zł"),
    ]
)
def test_prog_darmowej_dostawy(
    kalkulator, wartosc, dostawa, zaplata
):
    kalkulator.wypelnij(wartosc).oblicz()

    assert kalkulator.wynik() == (
        "0%", dostawa, zaplata
    )


@pytest.mark.parametrize(
    "wartosc, zaplata",
    [
        ("0.01", "15.01 zł"),
        ("10000.00", "10000.00 zł"),
    ]
)
def test_zakres_poprawny(kalkulator, wartosc, zaplata):
    kalkulator.wypelnij(wartosc).oblicz()

    assert kalkulator.bledy() == []
    assert kalkulator.tekst("do-zaplaty") == zaplata


@pytest.mark.parametrize(
    "wartosc",
    [
        "0.00",
        "10000.01",
        "-5",
        "abc",
        "",
        "12.345",
        "1 000.00",
    ]
)
def test_zakres_niepoprawny(kalkulator, wartosc):
    kalkulator.wypelnij(wartosc).oblicz()

    bledy = kalkulator.bledy()

    assert not kalkulator.jest_wynik()

    assert KOMUNIKAT, (
        f"Uzupełnij KOMUNIKAT. Tekst strony: {bledy!r}"
    )

    assert bledy == [KOMUNIKAT]