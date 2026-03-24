# test/test_ui.py
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
import allure
from config import URL
from token import TOKEN

@allure.title("Проверка окна регистрации для незарегистрированных пользователей")
def test_registration_window():
    driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
    driver.get(URL)

    # Клик по значку добавления в закладки
    bookmark_icon = driver.find_element(By.CLASS_NAME, 'chg-app-button--secondary')  
    bookmark_icon.click()

    # Проверка наличия окна регистрации
    assert driver.find_element(By.ID, 'chg-app-input_item').is_displayed() 
    driver.quit()

@allure.title("Добавление книги в корзину")
def test_add_to_cart():
    driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
    driver.get(URL)

    # Клик по кнопке "купить"
    buy_button = driver.find_element(By.CLASS_NAME, 'chg-app-button--primary')  
    buy_button.click()

    # Проверка добавления в корзину
    assert driver.find_element(By.CLASS_NAME, 'chg-indicator').text != '0' 
    driver.quit()

@allure.title("Количество книг в корзине")
def test_cart_count_display():
    driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
    driver.get(URL)

    # Добавление книги в корзину
    driver.find_element(By.CLASS_NAME, 'buy-button').click()
    
    # Проверка значка количества добавленных книг
    assert driver.find_element(By.CLASS_NAME, 'chg-indicator').is_displayed()  
    driver.quit()

@allure.title("Поиск по символам")
def test_search_with_special_characters():
    driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
    driver.get(URL)

    # Ввод символов в поисковое поле
    search_field = driver.find_element(By.NAME, 'app-search') 
    search_field.send_keys("!!!")
    search_field.submit()

    # Проверка результата поиска
    assert "Похоже, у нас такого нет" in driver.page_source 
    driver.quit()

@allure.title("История запросов по поиску")
def test_search_history():
    driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
    driver.get(URL)

    # Клик по полю поиска
    search_field = driver.find_element(By.NAME, 'app-search')  
    search_field.click()

    # Проверка отображения истории запросов
    assert driver.find_element(By.CLASS_NAME, 'suggest-clearable_caption').is_displayed()  
    driver.quit()