"""Fixture dla testów kalkulatora SklepTO."""
import pytest
from selenium import webdriver

from kalkulator import Kalkulator


@pytest.fixture
def driver():
    drv = webdriver.Chrome()
    drv.implicitly_wait(0)
    yield drv
    drv.quit()


@pytest.fixture
def kalkulator(driver):
    return Kalkulator(driver).otworz()