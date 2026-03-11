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

bypass_iframe()
bypass_dismissable()
bypass_push()

articles = WebDriverWait(driver, 10).until(EC.visibility_of_all_elements_located((By.CLASS_NAME, "widget__head")))
articles[0].click()
bypass_dismissable()
bypass_push()

check_mem = driver.current_url
print(check_mem)

if "membership" in check_mem:
    driver.back()
    driver.execute_script("arguments[0].scrollIntoView(true)", articles[1])
    articles[1].click()

#if there's a lead video check that it works
try:
    lead_video = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CLASS_NAME, "ssmp-poster")))
    print("video lead exists")
    caption = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.CLASS_NAME, "photo-caption")))
    driver.execute_script("arguments[0].scrollIntoView(true)", caption)
    lead_video.click()
    time.sleep(4)
    lead_video.click()
except Exception as e:
    print(e)

#check author elements
#driver.execute_script("argument[0].scrollIntoView(true)", WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.CLASS_NAME, ".custom-author__name-desc"))))
try:
    author_name = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.CLASS_NAME,"custom-author__name-desc")))
    print("author name")
    author_name.click()
    current_url = driver.current_url
    print(current_url)
except Exception as e:
    #test engagement bar
    if 'id="sElement_Engagement"' in e:
        eng_bar = driver.find_element(By.CLASS_NAME, "site-logo")
    print(e)

#testing tldr
try:
    outer_tldr = driver.find_element(By.CSS_SELECTOR, '.main-post__middle .widget__body:last-child')
    border_color = outer_tldr.value_of_css_property('border-color')
    print(border_color)

    tldr = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.CLASS_NAME, "widget__subheadline-text")))
except Exception as e:
    if outer_tldr and e:
        print("tldr has no content")
#testing description body
try: 
    desc = driver.find_element(By.CLASS_NAME, "body-description")
    driver.execute_script("arguments[0].scrollIntoView(true)", desc)
except Exception as e:
    print(e)

try:
    newsletter_wrapper = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, "template-container")))
    iframe = newsletter_wrapper.find_element(By.TAG_NAME, "iframe")
    driver.switch_to.frame(iframe)
    newsletter_input = driver.find_element(By.ID, "pn-email")
    newsletter_input.send_keys("testemail123")
    newsletter_input.send_keys(Keys.ENTER)

except Exception as e:
    print(e)

try:
    print("checking headline")
    check_headline = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.XPATH, "*.//h1[(@class='widget__headline')]//span[(@class='widget__headline-text')]")))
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

fields = ["firefox_windows"]



filename = "article_testcases.csv"

with open(filename, "w") as csvfile:
    writer = csv.DictWriter(csvfile, fieldnames=fields)

    writer.writeheader()

    writer.writerows(test_cases)