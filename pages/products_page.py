import time

from selenium.webdriver.support.expected_conditions import text_to_be_present_in_element
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains

from base.base_class import  Base

class Product_page(Base):
    def __init__(self, driver):
        super().__init__(driver)

    #Locators
    price_min = "//input[@id='minnum_45']"
    price_max = "//input[@id='maxnum_45']"
    manufacturer = "//label[@for='prof_1000_8991']"
    product_year = "//label[@for='prof_5833_63953']"
    product_type = "//label[@for='prof_56_12400']"
    show_products = "//span[@class='ModelFilter__TxtBtnFormBlock']"
    main_word = "//h1[@class='Page__TitleActivePage']"
    accept_button = "//span[@data-label='accept_all']"

    #Getters
    def get_price_min(self):
        return WebDriverWait(self.driver, 15).until(EC.element_to_be_clickable((By.XPATH, self.price_min)))
    def get_price_max(self):
        return  WebDriverWait(self.driver, 15).until(EC.element_to_be_clickable((By.XPATH, self.price_max)))
    def get_manufacturer(self):
        return WebDriverWait(self.driver, 15).until(EC.element_to_be_clickable((By.XPATH, self.manufacturer)))
    def get_product_year(self):
        return WebDriverWait(self.driver, 15).until(EC.element_to_be_clickable((By.XPATH, self.product_year)))
    def get_product_type(self):
        return WebDriverWait(self.driver, 15).until(EC.element_to_be_clickable((By.XPATH, self.product_type)))
    def get_show_products(self):
        return WebDriverWait(self.driver, 15).until(EC.element_to_be_clickable((By.XPATH, self.show_products)))
    def get_main_word(self):
        return WebDriverWait(self.driver, 15).until(EC.element_to_be_clickable((By.XPATH, self.main_word)))
    def get_accept_button(self):
        return WebDriverWait(self.driver, 15).until(EC.element_to_be_clickable((By.XPATH, self.accept_button)))


    #Actions
    def click_accept_button(self):
        self.get_accept_button().click()
        print("Accept button is clicked")

    def input_price_min(self):
        self.get_price_min().send_keys("1000")
        print("Enter min price value")

    def input_price_max(self):
        self.get_price_max().send_keys("5000")
        print("Enter max price value")

    def select_manufacturer(self):
        self.get_manufacturer().click()
        print("Select manufacturer")

    def select_product_year(self):
        self.get_product_year().click()
        print("Select product year")

    def scroll_down(self):
        actions = ActionChains(self.driver)
        actions.scroll_by_amount(0, 500).perform()

    def select_product_type(self):
        self.get_product_type().click()
        print("Select product type")

    def click_show_products(self):
        self.get_show_products().click()
        print("Click show products")

    #Methods
    def work_with_filters(self):
        self.click_accept_button()
        self.input_price_min()
        self.input_price_max()
        self.select_manufacturer()
        self.select_product_year()
        self.scroll_down()
        self.select_product_type()
        self.click_show_products()
        self.assert_word(self.get_main_word(),'Ноутбуки')



