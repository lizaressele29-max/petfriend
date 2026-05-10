import re

from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from .locators import LoginLocators, MainPageLocators, MyPetsLocators


class PetFriendsPage:
    def __init__(self, driver, base_url="https://petfriends.skillfactory.ru", timeout=10):
        self.driver = driver
        self.base_url = base_url.rstrip("/")
        self.wait = WebDriverWait(driver, timeout)

    def open_login_page(self):
        self.driver.get(f"{self.base_url}/login")

    def login(self, email, password):
        self.wait.until(EC.visibility_of_element_located(LoginLocators.EMAIL)).send_keys(email)
        self.wait.until(EC.visibility_of_element_located(LoginLocators.PASSWORD)).send_keys(password)
        self.wait.until(EC.element_to_be_clickable(LoginLocators.SUBMIT)).click()

    def open_my_pets(self):
        self.wait.until(EC.element_to_be_clickable(MainPageLocators.MY_PETS_LINK)).click()
        self.wait.until(EC.visibility_of_element_located(MyPetsLocators.USER_STATISTICS))

    def main_title(self):
        return self.wait.until(EC.visibility_of_element_located(MainPageLocators.TITLE)).text

    def pet_count_from_statistics(self):
        statistics = self.wait.until(EC.visibility_of_element_located(MyPetsLocators.USER_STATISTICS)).text
        match = re.search(r"Питомцев:\s*(\d+)", statistics)
        if match is None:
            raise AssertionError(f"Не удалось найти количество питомцев в статистике: {statistics}")
        return int(match.group(1))

    def pet_rows(self):
        return self.wait.until(EC.presence_of_all_elements_located(MyPetsLocators.PET_ROWS))

    def pet_images(self):
        return self.wait.until(EC.presence_of_all_elements_located(MyPetsLocators.PET_IMAGES))

    def pet_names(self):
        return self.wait.until(EC.presence_of_all_elements_located(MyPetsLocators.PET_NAMES))

    def pet_breeds(self):
        return self.wait.until(EC.presence_of_all_elements_located(MyPetsLocators.PET_BREEDS))

    def pet_ages(self):
        return self.wait.until(EC.presence_of_all_elements_located(MyPetsLocators.PET_AGES))
