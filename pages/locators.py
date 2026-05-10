from selenium.webdriver.common.by import By


class LoginLocators:
    EMAIL = (By.ID, "email")
    PASSWORD = (By.ID, "pass")
    SUBMIT = (By.CSS_SELECTOR, 'button[type="submit"]')


class MainPageLocators:
    TITLE = (By.TAG_NAME, "h1")
    MY_PETS_LINK = (By.LINK_TEXT, "Мои питомцы")


class MyPetsLocators:
    USER_STATISTICS = (By.CSS_SELECTOR, ".\\.col-sm-4.left")
    PET_ROWS = (By.CSS_SELECTOR, "#all_my_pets table tbody tr")
    PET_IMAGES = (By.CSS_SELECTOR, "#all_my_pets table tbody tr th img")
    PET_NAMES = (By.CSS_SELECTOR, "#all_my_pets table tbody tr td:nth-child(2)")
    PET_BREEDS = (By.CSS_SELECTOR, "#all_my_pets table tbody tr td:nth-child(3)")
    PET_AGES = (By.CSS_SELECTOR, "#all_my_pets table tbody tr td:nth-child(4)")
