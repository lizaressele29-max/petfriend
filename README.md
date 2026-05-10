# PetFriends Selenium Waits

Проект для домашней работы 30.5.1 по Selenium: проверка карточек и таблицы питомцев на сайте PetFriends.

## Что проверяется

Тест `test_all_pet_cards_have_required_data_with_implicit_wait`:

- авторизуется на сайте;
- переходит в раздел `Мои питомцы`;
- использует настройку `driver.implicitly_wait(10)`;
- проверяет элементы питомцев;
- убеждается, что у каждого питомца есть имя, порода и возраст.

Тест `test_my_pets_table_with_explicit_waits`:

- авторизуется на сайте;
- переходит в раздел `Мои питомцы`;
- использует явные ожидания `WebDriverWait`;
- проверяет, что количество строк таблицы равно количеству питомцев из статистики;
- проверяет, что хотя бы у половины питомцев есть фото;
- проверяет, что у всех питомцев есть имя, порода и возраст;
- проверяет, что имена питомцев не повторяются;
- проверяет, что нет полных дублей по сочетанию имя + порода + возраст.

## Установка

```bash
python -m pip install -r requirements.txt
```

## Запуск

По умолчанию используются учебные данные из материалов:

- email: `vasya@mail.com`
- password: `12345`

Запуск всех тестов:

```bash
pytest
```

Запуск с видимым браузером:

```bash
pytest --headed
```

Запуск со своими учетными данными:

```bash
set PETFRIENDS_EMAIL=your_email@example.com
set PETFRIENDS_PASSWORD=your_password
pytest
```

Для macOS/Linux:

```bash
export PETFRIENDS_EMAIL=your_email@example.com
export PETFRIENDS_PASSWORD=your_password
pytest
```

## Структура

- `conftest.py` - фикстуры PyTest, настройка Chrome и `implicitly_wait`.
- `pages/` - локаторы и Page Object.
- `tests/` - тесты домашнего задания.
- `requirements.txt` - зависимости.

ChromeDriver вручную скачивать не нужно: Selenium Manager подберет драйвер автоматически.
