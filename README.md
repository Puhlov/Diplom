Этот проект содержит UI и API тесты для сайта [Читай-город](https://www.chitai-gorod.ru/). Тесты написаны на Python с использованием фреймворков `pytest` и `selenium`.


## Запуск тестов

 Установите зависимости:
   ```bash
   pip install -r requirements.txt

Запуск теста:
pytest --alluredir=allure-results

Для получения отчета выполните:
allure serve allure-results

