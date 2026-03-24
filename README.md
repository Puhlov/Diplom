# UI Тесты для сайта Читай-город

Этот проект содержит UI тесты для сайта [Читай-город](https://www.chitai-gorod.ru/). Тесты написаны на Python с использованием фреймворков `pytest` и `selenium`.

## Структура проекта
project/ │ ├── README.md ├── requirements.txt ├── config.py ├── token.py └── test/ ├── init.py └── test_ui.py


## Запуск тестов

 Установите зависимости:
   ```bash
   pip install -r requirements.txt

Запуск теста:
pytest --alluredir=allure-results

Для получения отчета выполните:
allure serve allure-results

