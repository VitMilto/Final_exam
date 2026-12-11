import time
import allure
from selenium import webdriver

from pages.main_page import Main_page
from pages.products_page import Product_page
from pages.selected_product_page import Selected_product_page
from pages.shop_page import Shop_page
from pages.final_page import Final_page

@allure.description("Test buy Product")
def test_select_product():
    driver = webdriver.Chrome()


    print("Start Test")

    mp = Main_page(driver)
    mp.open_section()
    time.sleep(1)



    pp = Product_page(driver)
    pp.work_with_filters()



    spp = Selected_product_page(driver)
    spp.select_first_product_and_verify()



    shp = Shop_page(driver)
    shp.buy_product()


    fp = Final_page(driver)
    fp.final_actions()


    driver.quit()


