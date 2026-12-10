

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from base.base_class import  Base

class Main_page(Base):
    url = 'https://shop.by/'
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    # Locators
    section = "//a[@data-testid='fast-link-5']"
    accept_button = "//span[@data-label='accept_all']"


    #Getters
    def get_section(self):
        return WebDriverWait(self.driver, 15).until(EC.element_to_be_clickable((By.XPATH, self.section)))
    def get_accept_button(self):
        return WebDriverWait(self.driver, 15).until(EC.element_to_be_clickable((By.XPATH, self.accept_button)))


    #Actions
    def click_accept_button(self):
        self.get_accept_button().click()
        print("Accept button is clicked")

    def clik_section(self):
        self.get_section().click()
        print("Open section")


    #Methods
    def open_section(self):
        self.driver.get(self.url)
        self.driver.maximize_window()
        self.get_current_url()
        self.click_accept_button()
        self.get_section().click()
        self.assert_url('https://shop.by/noutbuki/')