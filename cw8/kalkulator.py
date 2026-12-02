"""Klasa pomocnicza do obsługi strony kalkulator.php (SklepTO)."""
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from konfiguracja import SKLEPTO_URL


class Kalkulator:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(
            driver, 5,
            ignored_exceptions=[WebDriverException]
        )

    def otworz(self):
        self.driver.get(f"{SKLEPTO_URL}/kalkulator.php")
        return self

    def wypelnij(self, wartosc, karta=False, kod="",
                 dostawa="kurier"):

        pole = self.driver.find_element(By.ID, "wartosc")
        pole.clear()

        if wartosc:
            pole.send_keys(wartosc)

        checkbox = self.driver.find_element(By.ID, "karta")

        if checkbox.is_selected() != karta:
            checkbox.click()

        pole_kodu = self.driver.find_element(By.ID, "kod")
        pole_kodu.clear()

        if kod:
            pole_kodu.send_keys(kod)

        self.driver.find_element(
            By.ID, f"dostawa-{dostawa}"
        ).click()

        return self

    def oblicz(self):
        przycisk = self.driver.find_element(By.ID, "oblicz")
        przycisk.click()

        self.wait.until(EC.staleness_of(przycisk))

        return self

    def tekst(self, id_elementu):
        return self.driver.find_element(
            By.ID, id_elementu
        ).text

    def wynik(self):
        return tuple(
            self.tekst(id_)
            for id_ in (
                "rabat",
                "koszt-dostawy",
                "do-zaplaty"
            )
        )

    def bledy(self):
        return [
            e.text for e in self.driver.find_elements(
                By.CSS_SELECTOR, "#bledy li.blad"
            )
        ]

    def jest_wynik(self):
        return bool(
            self.driver.find_elements(By.ID, "wynik")
        )

    def jest_info_o_kodzie(self):
        return bool(
            self.driver.find_elements(By.ID, "kod-info")
        )