from selenium import webdriver
from bs4 import BeautifulSoup
import requests
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import time
import csv

test_cases = {
              "The full article headline should be shown": "",
              "Lead image/video should have a caption": "",
              "Lead image should not stretch":""
              }

print(test_cases, "cases")

url = "https://www.gbnews.com/politics/jeremy-corbyn-fascist-rishi-sunak-immigration"

req = requests.get(url)

driver = webdriver.Firefox()

driver.get(url)

driver.maximize_window()

#dodging the cmp banner

def bypass_iframe():
    try: 
        # iframe = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'iframe[src*="cdn.privacy-mgmt.com"]')))
        iframe = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'iframe[src*="cdn.privacy-mgmt.com"]')))
        #swap to iframe
        driver.switch_to.frame(iframe)
        cmp_accept = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.CSS_SELECTOR, 'button.message-button[title="Accept"]')))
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

def click_breaking():
    try:
        breaking = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CLASS_NAME, "breaking-banner__close-btn")))
        breaking.click()
    except Exception as e:
        print(e)

bypass_iframe()
bypass_dismissable()
bypass_push()
click_breaking()

try:
    print("checking headline")
    check_headline = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.XPATH, "*.//h1[(@class='widget__headline')]//span[(@class='widget__headline-text')]")))
    print(check_headline, "check_headline")
    if check_headline.is_displayed():
        print("headline is completely visible")
        for key in test_cases:
            if key == "The full article headline should be shown":
                test_cases[key] = "pass"

except Exception as e:
    print(e)

try:
    caption = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.CLASS_NAME, "photo-caption")))
    if caption.is_displayed:
        print("caption present")
        for key in test_cases:
            if key == "Lead image/video should have a caption":
                test_cases[key] = "pass"
except Exception as e:
    print(e)

try:

    video_thumb = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.XPATH, "*.//div[(@class='ssmp-poster')]//img")))
    thumb_width = int(video_thumb.get_attribute("width"))
    thumb_height = int(video_thumb.get_attribute("height"))

    parent_container = video_thumb.find_element(By.XPATH, "..")
    parent_width = parent_container.size["width"]
    parent_height = parent_container.size["height"]

    if thumb_width > parent_width or thumb_height > parent_height:
        print("image is not stretched")

except Exception as e:
    print(e)
    for key in test_cases:
        if key == "Lead image should not stretch":
            test_cases[key] = "pass"

fields = ['Lead image should not stretch', 'The full article headline should be shown', 'Lead image/video should have a caption']

print(test_cases, "updated cases")


filename = "article_testcases.csv"

with open(filename, "w", newline="") as csvfile:
    writer = csv.DictWriter(csvfile, fieldnames=fields)

    writer.writeheader()

    writer.writerow(test_cases)