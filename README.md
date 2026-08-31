# Автотесты Stellar Burgers

UI-автотесты для веб-приложения [Stellar Burgers](https://stellarburgers.education-services.ru/),
реализованные на Selenium WebDriver + pytest по паттерну Page Object,
с поддержкой запуска в Google Chrome и Mozilla Firefox и генерацией Allure-отчёта.

## Структура проекта

```
stellar_burgers_tests/
├── conftest.py                  # фикстуры: драйвер, page-объекты, авторизация
├── data.py                      # тестовые данные: URL, тайм-ауты, учётка тестового пользователя
├── pytest.ini                   # конфигурация pytest
├── requirements.txt             # зависимости проекта
├── helpers/                    # создание тестового пользоватеся посредством API
│   └── api_helpers.py
├── locators/                    # локаторы, сгруппированные по страницам
│   ├── main_page_locators.py
│   ├── login_page_locators.py
│   └── order_feed_page_locators.py
├── pages/                       # Page Object классы
│   ├── base_page.py             # общие методы работы с элементами
│   ├── main_page.py             # страница конструктора бургера
│   ├── login_page.py            # страница авторизации
│   └── order_feed_page.py       # страница «Лента заказов»
└── tests/                       # тесты, разделённые по функциональности
    ├── test_navigation.py       # переходы между разделами
    ├── test_ingredients.py      # модальное окно ингредиента, счётчик
    └── test_order_feed.py       # счётчики и статус в ленте заказов
```

## Установка

```shell
pip install -r requirements.txt
```

## Запуск тестов

`pytest.ini` уже содержит `addopts = --alluredir=allure-results --clean-alluredir`,
поэтому результаты для Allure пишутся автоматически при любом запуске — отдельный флаг
указывать не обязательно.

По умолчанию (без флага `--browser`) каждый тест выполняется дважды — сначала в Chrome,
затем в Firefox (фикстура `driver` параметризована списком браузеров):

```shell
pytest -v
```

В выводе это будет видно как `test_name[chrome]` и `test_name[firefox]` — оба прогона
одного теста идут подряд, один за другим, прежде чем pytest перейдёт к следующему тесту.

Запуск только в одном браузере:

```shell
pytest tests/ -v --browser=chrome
pytest tests/ -v --browser=firefox
```

Запуск тестов одного файла:

```shell
pytest tests/test_ingredients.py -v
```

## Просмотр Allure-отчёта

```shell
# запустить локальный веб-сервер с отчётом (открывается в браузере автоматически)
allure serve allure-results

# либо сгенерировать статический HTML и открыть его
allure generate allure-results --clean -o allure-report
allure open allure-report
```
