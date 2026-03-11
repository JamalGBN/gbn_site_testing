from selenium import webdriver
from bs4 import BeautifulSoup
import requests
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import time

url = "https://www.gbnews.com/"

req = requests.get(url)

driver = webdriver.Chrome()

driver.get(url)

driver.maximize_window()

# #dodging the cmp banner

#####################################################################################################################################################################
# FUNCTIONS #
#####################################################################################################################################################################

def bypass_iframe():
    try: 
        # iframe = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'iframe[src*="cdn.privacy-mgmt.com"]')))
        iframe = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'iframe[src*="cdn.privacy-mgmt.com"]')))
        #swap to iframe
        driver.switch_to.frame(iframe)
        cmp_accept = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.CLASS_NAME, 'message-button')))
        cmp_accept.click()
        driver.switch_to.default_content()
        second_layer = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, 'iframe[src*="https://cdn.privacy-mgmt.com/privacy-manager/index.html"]')))
        driver.switch_to.frame(second_layer)
        cmp_save = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CLASS_NAME, 'sp_choice_type_SAVE_AND_EXIT')))
        cmp_save.click()
        print("cmp evaded")
        driver.switch_to.default_content()
    except Exception as e:
        print(e)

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

def bypass_push():
    try:
        popup = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.CLASS_NAME, "pw-subscribe-popup-button")))
        popup.click()
    except Exception as e:
        print(e) 
driver.implicitly_wait(3)
try: 
    cmp_options()
    cmp_accept = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.CLASS_NAME, 'message-button')))
    cmp_accept.click()
    driver.switch_to.default_content()
    second_layer = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, 'iframe[src*="https://cdn.privacy-mgmt.com/privacy-manager/index.html"]')))
    driver.switch_to.frame(second_layer)

    #check partial consent
    cmp_slider = driver.find_elements(By.CLASS_NAME, "pm-switch")
    for i in range(len(cmp_slider)):
        if i < 2:
            driver.implicitly_wait(2)
            time.sleep(2)
            cmp_slider[i].click()
    cmp_save = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CLASS_NAME, 'sp_choice_type_SAVE_AND_EXIT')))
    cmp_save.click()
    print("cmp evaded")
    driver.switch_to.default_content()
    bypass_push()
    try:
        ad_unit = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.ID, "ad_unit")))
        # ad_billboard = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CLASS_NAME, "ad--billboard")))
        # ad_loaded = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CSS_SELECTOR, "[id*=google_ads_iframe]")))
        
        print("billboard ad found")
        bypass_push()
        ad_unit.click()
        #ad_billboard = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.CSS_SELECTOR, 'iframe[title*="advertisement"]')))
        ad_unit.click()
        current_url = driver.current_url
        print(current_url, "current url :)")
        if current_url == "https://www.gbnews.com/":
            sidebar_ad = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CLASS_NAME, "stiky_sky left")))
            print("left sky ad found")
            sidebar_ad.click()
            print(current_url, "new url")
    except Exception as e:
        print(e)


    driver.switch_to.default_content()
except Exception as e:
    print(e)
bypass_dismissable()
bypass_push()

#check rejected consent



#check cmp fully opted in

driver = webdriver.Chrome()

driver.get(url)

driver.maximize_window()

#second layer#

try:
    iframe = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'iframe[src*="cdn.privacy-mgmt.com"]')))
    #swap to iframe
    driver.switch_to.frame(iframe)
    cmp_accept_all = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CLASS_NAME, 'sp_choice_type_ACCEPT_ALL')))
    cmp_accept_all.click()
    driver.switch_to.default_content()
    print("cmp accepted")
except Exception as e:
    print(e)

try:
    iframe = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'iframe[src*="cdn.privacy-mgmt.com"]')))
    driver.switch_to.frame(iframe)
    cmp_accept = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CLASS_NAME, 'sp_choice_type_11')))
    cmp_accept.click()
    driver.switch_to.default_content()
    print("cmp accepted")
except Exception as e:
    print(e)


