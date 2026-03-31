from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

class MainPage:
    def __init__(self, driver: WebDriver):
        self.driver = driver

    def open(self):
        self.driver.get("https://www.chitai-gorod.ru/")

    def click_bookmark(self):
        bookmark_icon = self.driver.find_element(By.XPATH, '//*[@id="recommendations"]/div/div/div/div/div/div[2]/article/div[3]/div[5]/button[2]/div/span')  
        bookmark_icon.click()

    def click_buy(self):
        buy_button = self.driver.find_element(By.XPATH, '//*[@id="novelty"]/div/div/div/div/div/div[1]/article/div[2]/div[5]/button[1]')  
        buy_button.click()

    def get_cart_count(self):
        return self.driver.find_element(By.XPATH, '//*[@id="__nuxt"]/div/div[2]/div/div/header/div/div[2]/button[3]/span[1]/div').text  

    def search(self, query):
        search_field = self.driver.find_element(By.NAME, 'phrase')  
        search_field.send_keys(query)
        search_field.submit()

    def is_registration_popup_displayed(self):
        return self.driver.find_element(By.ID, 'chg-app-input_item').is_displayed() 

    def is_search_history_displayed(self):
        return self.driver.find_element(By.CLASS_NAME, 'suggest-list_link').is_displayed() 