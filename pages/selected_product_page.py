import time

from selenium.webdriver.support.expected_conditions import text_to_be_present_in_element
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains

from base.base_class import  Base

class Selected_product_page(Base):
    def __init__(self, driver):
        super().__init__(driver)

    #Locators
    product = "//a[@class='ModelList__LinkModel Page__GA4LinkBlock'][1]"


    #Getters
    def get_product(self):
        return WebDriverWait(self.driver, 15).until(EC.element_to_be_clickable((By.XPATH, self.product)))

    #Actions

    def select_first_product_and_verify(self):
        product_element = self.get_product()
        expected_href = product_element.get_attribute("href")
        print("Selected product href: " + expected_href)
        product_element.click()

        # WebDriverWait(self.driver, 15).until(
        #     EC.url_changes(expected_href)
        # )
        current_url = self.driver.current_url
        print("Selected product page url:", current_url)

        assert expected_href in current_url or current_url in expected_href, \
            f"Wrong product opened. Expected {expected_href}, got {current_url}"

        print("Correct product opened.")

    #Methods
    def select_product(self):
        self.select_first_product_and_verify()
        self.get_screenshot()



