import requests
import pytest
import allure
from config import BASE_URL

class TestBookSearch:
    
    @allure.title("Поиск по названию на кириллице – 'ведьмак'")
    @allure.step("Отправка запроса на поиск книги")
    def test_search_cyrillic(self):
        response = requests.get(f"{BASE_URL}search", params={"q": "ведьмак"})
        assert response.status_code == 200, "Запрос не удался"
        assert len(response.json().get("results", [])) > 0, "Результаты поиска пусты"

    @allure.title("Поиск по названию на латинице – 'happy'")
    @allure.step("Отправка запроса на поиск книги")
    def test_search_latin(self):
        response = requests.get(f"{BASE_URL}search", params={"q": "happy"})
        assert response.status_code == 200, "Запрос не удался"
        assert len(response.json().get("results", [])) > 0, "Результаты поиска пусты"

    @allure.title("Поиск с цифровым значением – '1145'")
    @allure.step("Отправка запроса на поиск книги")
    def test_search_numeric(self):
        response = requests.get(f"{BASE_URL}search", params={"q": "1145"})
        assert response.status_code == 200, "Запрос не удался"
        assert len(response.json().get("results", [])) == 0, "Неверный результат для числового значения"

    @allure.title("Поиск с пустым значением")
    @allure.step("Отправка запроса на поиск книги")
    def test_search_empty(self):
        response = requests.get(f"{BASE_URL}search", params={"q": ""})
        assert response.status_code == 200, "Запрос не удался"
        assert 'error' in response.json(), "Ожидали ошибку при пустом запросе"

    @allure.title("Поиск с неверным названием книги – 'гарри питер'")
    @allure.step("Отправка запроса на поиск книги")
    def test_search_invalid(self):
        response = requests.get(f"{BASE_URL}search", params={"q": "гарри питер"})
        assert response.status_code == 200, "Запрос не удался"
        assert len(response.json().get("results", [])) == 0, "Результаты поиска не должны содержать данных"