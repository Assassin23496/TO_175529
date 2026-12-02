"""Warunek W3 "poprawny kod": wielkość liter i kody niepoprawne."""
import pytest


@pytest.mark.parametrize(
    "kod",
    [
        "STUDENT10",
        "student10",
        "Student10",
    ]
)
def test_kod_poprawny(kalkulator, kod):

    kalkulator.wypelnij(
        "100.00", kod=kod
    ).oblicz()

    assert kalkulator.wynik() == (
        "10%",
        "15.00 zł",
        "105.00 zł"
    )

    assert not kalkulator.jest_info_o_kodzie()


@pytest.mark.parametrize(
    "kod",
    [
        "STUDENT11",
        "STUDENT1",
        "STUDENT100",
        "STUDENT 10",
    ]
)
def test_kod_niepoprawny(kalkulator, kod):

    kalkulator.wypelnij(
        "100.00", kod=kod
    ).oblicz()

    assert kalkulator.wynik() == (
        "0%",
        "15.00 zł",
        "115.00 zł"
    )

    assert kalkulator.jest_info_o_kodzie()


def test_pusty_kod_bez_komunikatu(kalkulator):

    kalkulator.wypelnij(
        "100.00", kod=""
    ).oblicz()

    assert kalkulator.wynik() == (
        "0%",
        "15.00 zł",
        "115.00 zł"
    )

    assert not kalkulator.jest_info_o_kodzie()