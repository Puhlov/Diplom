# tests/test_ui.py
import pytest
import allure
from pages.main_page import MainPage

@allure.title("Проверка окна регистрации для незарегистрированных пользователей")
def test_registration_window(driver):
    page = MainPage(driver)
    page.open()
    
    with allure.step("Нажимаем значок добавления в закладки"):
        page.click_bookmark()

    with allure.step("Проверяем наличие окна регистрации"):
        assert page.is_registration_popup_displayed()

@allure.title("Добавление книги в корзину")
def test_add_to_cart(driver):
    page = MainPage(driver)
    page.open()
    
    with allure.step("Нажимаем кнопку 'Купить'"):
        page.click_buy()

    with allure.step("Проверяем добавление книги в корзину"):
        assert page.get_cart_count() != '0'

@allure.title("Количество книг в корзине")
def test_cart_count_display(driver):
    page = MainPage(driver)
    page.open()
    
    with allure.step("Добавляем книгу в корзину"):
        page.click_buy()
    
    with allure.step("Проверяем отображение количества книг в корзине"):
        assert page.get_cart_count() != '0'

@allure.title("Поиск по символам")
def test_search_with_special_characters(driver):
    page = MainPage(driver)
    page.open()

    with allure.step("Вводим специальные символы в поисковое поле"):
        page.search("!!!")

    with allure.step("Проверяем результат поиска"):
        assert "Похоже, у нас такого нет" in driver.page_source  

@allure.title("История запросов по поиску")
def test_search_history(driver):
    page = MainPage(driver)
    page.open()

    with allure.step("Кликаем по полю поиска"):
        search_field = self.driver.find_element(By.NAME, 'phrase')  
        search_field.click()

    with allure.step("Проверяем отображение истории запросов"):
        assert page.is_search_history_displayed()