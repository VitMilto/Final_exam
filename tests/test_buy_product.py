import time
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support import expected_conditions as EC
from pages.main_page import Main_page
from pages.products_page import Product_page
from pages.selected_product_page import Selected_product_page
from pages.shop_page import Shop_page
from pages.final_page import Final_page

def test_select_product():
    driver = webdriver.Chrome()


    print("Start Test")

    mp = Main_page(driver)
    mp.open_section()
    time.sleep(1)



    pp = Product_page(driver)
    pp.work_with_filters()
    time.sleep(1)


    spp = Selected_product_page(driver)
    spp.select_first_product_and_verify()
    time.sleep(1)


    shp = Shop_page(driver)
    shp.buy_product()
    time.sleep(3)

    fp = Final_page(driver)
    fp.final_actions()
    time.sleep(3)

    driver.quit()


