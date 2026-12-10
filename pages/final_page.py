import time

from selenium.webdriver.support.expected_conditions import text_to_be_present_in_element
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains

from base.base_class import  Base

class Final_page(Base):
    def __init__(self, driver):
        super().__init__(driver)

    #Locators
    city = "//input[@placeholder='Город']"
    full_name = "//input[@placeholder='Ф.И.О. Получателя']"
    phone = "//input[@placeholder='Мобильный телефон заказчика']"
    email = "//input[@placeholder='E-mail']"
    finish_button = "//button[@class='el-button confirm_btn el-button--primary']"


    #Getters
    def get_city(self):
        return WebDriverWait(self.driver, 15).until(EC.element_to_be_clickable((By.XPATH, self.city)))
    def get_full_name(self):
        return  WebDriverWait(self.driver, 15).until(EC.element_to_be_clickable((By.XPATH, self.full_name)))
    def get_phone(self):
        return WebDriverWait(self.driver, 15).until(EC.element_to_be_clickable((By.XPATH, self.phone)))
    def get_email(self):
        return WebDriverWait(self.driver, 15).until(EC.element_to_be_clickable((By.XPATH, self.email)))
    def get_finish_button(self):
        return WebDriverWait(self.driver, 15).until(EC.element_to_be_clickable((By.XPATH, self.finish_button)))



    #Actions
    def input_city(self, city):
        self.get_city().send_keys(city)
        print("Enter city")

    def input_full_name(self, full_name):
        self.get_full_name().send_keys(full_name)
        print("Enter full name")

    def input_phone(self, phone):
        self.get_phone().send_keys(phone)
        print("Enter phone number")

    def input_email(self, email):
        self.get_email().send_keys(email)
        print("Enter email")
    def click_finish_button(self):
        self.get_finish_button().click()
        print("Finish button is clicked")



    #Methods
    def final_actions(self):
        self.input_city('Brest')
        self.input_full_name('Test Testovisch')
        self.input_phone('465465756')
        self.input_email('sfghgh@sdfhfgh.com')
        print("Final we click last button on the shop")



