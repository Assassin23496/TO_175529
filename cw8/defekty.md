# Raport defektu – BUG-01

**Tytuł:** Nieprawidłowe naliczanie rabatu w kalkulatorze zamówienia.

**Wymaganie:** R-1.

**Kroki odtworzenia:**
1. Otworzyć http://localhost/sklepto/kalkulator.php.
2. Wprowadzić wartość zamówienia 250.00 zł.
3. Zaznaczyć kartę stałego klienta.
4. Wprowadzić kod STUDENT10.
5. Wybrać dostawę kurierską.
6. Kliknąć przycisk Oblicz.

**Wynik oczekiwany:**
- Rabat: 15%.
- Koszt dostawy: 0.00 zł.
- Do zapłaty: 212.50 zł.

**Wynik rzeczywisty:**
- Rabat: 20%.
- Koszt dostawy: 0.00 zł.
- Do zapłaty: 200.00 zł.

**Waga:** Wysoka – nieprawidłowy rabat powoduje straty finansowe sklepu.

**Testy wykrywające defekt:**
- test_regula[R1]
- test_regula[R3]
- test_regula_get[R1]
- test_regula_get[R3]
- test_regula_minimalna[M1]

**Status:** Defekt potwierdzony w testach automatycznych.

## Zrzut ekranu
![img.png](img.png)

## Sprawdzenie zaokrąglania

Wartość koszyka: 0,05 zł.
Rabat: 10%.
Wynik matematyczny: 0,045 zł.
Wynik aplikacji: 0,05 zł.

Aplikacja zaokrągla wynik do 0,05 zł.
Specyfikacja nie określa metody zaokrąglania.

Pytanie do analityka:
Czy kwotę 0,045 zł należy zaokrąglić do 0,04 zł
czy do 0,05 zł?