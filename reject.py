from selenium import webdriver
from bs4 import BeautifulSoup
import requests
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import time

url = "https://www.gbnews.com/"

driver = webdriver.Firefox()

driver.get(url)

driver.maximize_window()

def cmp_options():
    try:
        iframe = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'iframe[src*="cdn.privacy-mgmt.com"]')))
        #swap to iframe
        driver.switch_to.frame(iframe)
    except Exception as e:
        print(e)

def bypass_dismissable():
    try:
        iframe = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.CLASS_NAME, 'tp-iframe-wrapper')))
        print(iframe, "iframe")
        # driver.switch_to.frame(iframe)
        tp_close = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CLASS_NAME, "tp-close")))
        tp_close.click()
        driver.switch_to.default_content()
    except Exception as e:
        print(e)
        print("piano dimiss fail")

def bypass_push():
    try:
        popup = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.CLASS_NAME, "pw-subscribe-popup-button")))
        popup.click()
    except Exception as e:
        print(e)
        print("push fail")

try: 
    cmp_options()
    cmp_accept = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.CLASS_NAME, 'message-button')))
    cmp_accept.click()
    driver.switch_to.default_content()
    second_layer = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, 'iframe[src*="https://cdn.privacy-mgmt.com/privacy-manager/index.html"]')))
    driver.switch_to.frame(second_layer)

    cmp_reject = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CLASS_NAME, 'sp_choice_type_REJECT_ALL')))
    cmp_reject.click()
    bypass_dismissable()
    bypass_push()
    print("cmp rejected")
except Exception as e:
    print(e)



# try:
#     time.sleep(5)
#     ad_billboard = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CLASS_NAME, "ad--billboard")))
    
#     print("adbillboard")
#     # time.sleep(5)
#     # if (ad_billboard):
#     #     ad_billboard.click()
#     # current_url = driver.current_url
#     # print(current_url)
# except Exception as e:
#     print(e)