import pytest

from pages.petfriends_page import PetFriendsPage


pytestmark = pytest.mark.ui


def test_all_pet_cards_have_required_data_with_implicit_wait(browser, base_url, credentials):
    """Проверка карточек питомцев с использованием implicitly_wait."""
    page = PetFriendsPage(browser, base_url)
    page.open_login_page()
    page.login(credentials["email"], credentials["password"])
    page.open_my_pets()

    images = browser.find_elements("css selector", "#all_my_pets table tbody tr th img")
    names = browser.find_elements("css selector", "#all_my_pets table tbody tr td:nth-child(2)")
    breeds = browser.find_elements("css selector", "#all_my_pets table tbody tr td:nth-child(3)")
    ages = browser.find_elements("css selector", "#all_my_pets table tbody tr td:nth-child(4)")

    assert len(names) > 0, "На странице пользователя не найдены питомцы"
    assert len(images) == len(names) == len(breeds) == len(ages)

    for index in range(len(names)):
        assert names[index].text != ""
        assert breeds[index].text != ""
        assert ages[index].text != ""


def test_my_pets_table_with_explicit_waits(browser, base_url, credentials):
    """Проверка таблицы питомцев с использованием WebDriverWait."""
    page = PetFriendsPage(browser, base_url)
    page.open_login_page()
    page.login(credentials["email"], credentials["password"])
    page.open_my_pets()

    pet_count = page.pet_count_from_statistics()
    rows = page.pet_rows()
    images = page.pet_images()
    names = page.pet_names()
    breeds = page.pet_breeds()
    ages = page.pet_ages()

    assert len(rows) == pet_count, "Количество строк таблицы не совпадает со статистикой пользователя"
    assert len([image for image in images if image.get_attribute("src")]) >= pet_count / 2

    pet_names = [name.text.strip() for name in names]
    pet_breeds = [breed.text.strip() for breed in breeds]
    pet_ages = [age.text.strip() for age in ages]

    for index in range(pet_count):
        assert pet_names[index] != ""
        assert pet_breeds[index] != ""
        assert pet_ages[index] != ""

    assert len(pet_names) == len(set(pet_names)), "В таблице есть питомцы с одинаковыми именами"

    pets = list(zip(pet_names, pet_breeds, pet_ages))
    assert len(pets) == len(set(pets)), "В таблице есть повторяющиеся питомцы"
