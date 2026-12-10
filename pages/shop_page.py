import time

from selenium.webdriver.support.expected_conditions import text_to_be_present_in_element
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains

from base.base_class import  Base

class Shop_page(Base):
    def __init__(self, driver):
        super().__init__(driver)

    #Locators
    shop_button = "//a[@data-testid='shop-link-button-promo'][1]"
    product_price = "//span[@class='product-price-bl-mini-value']"
    cart_price = "//span[@class='cart_price'][1]"
    add_to_cart_button = "//button[@class='product-button-col-mini__style white']"
    checkout_button = "//button[@class='el-button el-button--primary']"


    #Getters
    def get_shop_button(self):
        return WebDriverWait(self.driver, 15).until(EC.element_to_be_clickable((By.XPATH, self.shop_button)))
    def get_add_to_cart_button(self):
        return WebDriverWait(self.driver, 15).until(EC.element_to_be_clickable((By.XPATH, self.add_to_cart_button)))
    def get_shop_button(self):
        return WebDriverWait(self.driver, 15).until(EC.element_to_be_clickable((By.XPATH, self.shop_button)))
    def get_product_price(self):
        return WebDriverWait(self.driver, 15).until(EC.element_to_be_clickable((By.XPATH, self.product_price)))
    def get_cart_price(self):
        return WebDriverWait(self.driver, 15).until(EC.element_to_be_clickable((By.XPATH, self.cart_price)))
    def get_checkout_button(self):
        return WebDriverWait(self.driver, 15).until(EC.element_to_be_clickable((By.XPATH, self.checkout_button)))

    #Actions
    def click_shop_button(self):
        self.get_shop_button().click()
    def click_add_to_cart_button(self):
        self.get_add_to_cart_button().click()
    def click_checkout_button(self):
        self.get_checkout_button().click()

    #Methods
    def buy_product(self):
        # original_window = self.driver.current_window_handle
        self.get_shop_button().click()
        WebDriverWait(self.driver, 15).until(EC.number_of_windows_to_be(2))
        new_window = self.driver.window_handles[-1]
        self.driver.switch_to.window(new_window)
        print("Shop window is opened")
        self.click_add_to_cart_button()
        self.click_checkout_button()
        print("Cart is opened. Correct product in cart")
        self.get_screenshot()








