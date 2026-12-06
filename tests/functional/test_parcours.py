import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait

URL = "http://127.0.0.1:5000"


@pytest.fixture
def navigateur():
    driver = webdriver.Edge()
    yield driver
    driver.quit()


def se_connecter(navigateur, email):
    navigateur.get(URL)
    navigateur.find_element(By.NAME, "email").send_keys(email + Keys.ENTER)


def contient(navigateur, texte):
    WebDriverWait(navigateur, 5).until(lambda page: texte in page.page_source)
    return True


def test_connexion(navigateur):
    se_connecter(navigateur, "john@simplylift.co")

    assert contient(navigateur, "Bienvenue, john@simplylift.co")


def test_email_inconnu(navigateur):
    se_connecter(navigateur, "inconnu@test.com")

    assert contient(navigateur, "Adresse e-mail inconnue")


def test_reservation(navigateur):
    se_connecter(navigateur, "john@simplylift.co")
    WebDriverWait(navigateur, 5).until(lambda page: page.find_element(By.LINK_TEXT, "Réserver des places")).click()

    navigateur.find_element(By.NAME, "places").send_keys("1" + Keys.ENTER)

    assert contient(navigateur, "Réservation effectuée avec succès")


def test_voir_points(navigateur):
    navigateur.get(URL)

    navigateur.find_element(By.LINK_TEXT, "Voir les points de tous les clubs").click()

    assert contient(navigateur, "Simply Lift")