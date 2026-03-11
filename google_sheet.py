from selenium import webdriver
from bs4 import BeautifulSoup
import requests
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import time
from selenium.webdriver.chrome.options import Options

url = "https://docs.google.com/spreadsheets/d/1c_EXz6dZBdZCj9F8UEY0slE6fG5KWwMWdBefObOIL0s/edit#gid=1501539266"

url = "https://www.gbnews.com/"

req = requests.get(url)

driver = webdriver.Chrome()

# Navigate to the webpage you want to test
driver.get('https://www.example.com')

# driver = webdriver.Chrome()

driver.get(url)

driver.maximize_window()



#dodging the cmp banner

def bypass_iframe():
    try: 
        # iframe = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'iframe[src*="cdn.privacy-mgmt.com"]')))
        iframe = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'iframe[src*="cdn.privacy-mgmt.com"]')))
        #swap to iframe
        driver.switch_to.frame(iframe)
        cmp_accept = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.CLASS_NAME, 'button.message-button[title="Accept"]')))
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

driver.implicitly_wait(3)
bypass_iframe()
# dismissable_close = driver.find_element(By.CLASS_NAME, "tp-close")
driver.implicitly_wait(10)
# cmp_accept = driver.find_element(By.XPATH, '//div[@class="message-component message-button no-children focusable sp_choice_type_11" and @title="got it"]')
#cmp_accept = driver.find_element(By.CLASS_NAME, "message-container")

# if cmp_accept:
#     driver.click(cmp_accept)

# if dismissable_close:
#     driver.click(dismissable_close)

#check counter

checks = 0
# test live page

live_page_url = "https://www.gbnews.com/watch/live"
live_btn = driver.find_element(By.CLASS_NAME, "watch-live__button")
live_btn.click()
driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
# driver.implicitly_wait(15)
bypass_iframe()
# dismissable offer bypass
driver.implicitly_wait(5)

bypass_dismissable()
driver.execute_script("window.scrollTo(0, 0);")
try: 
    pushwoosh_popup = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CLASS_NAME, "pw-subscribe-popup-button")))
    pushwoosh_popup.click()
except Exception as e:
    print(e)
try:
    #check that live player loads and can be played and paused
    driver.implicitly_wait(2)
    live_play = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CLASS_NAME, "ssmp-content"))) #ssmp-poster
    driver.execute_script("arguments[0].scrollIntoView(true);", live_play)
    print(live_play, "live btn")
    live_play.click()
    driver.implicitly_wait(8)
    time.sleep(10)
    live_play.click()
    checks += 1
except Exception as e:
    print(e)

# test video controls

try:
    live_play.click()
    video_el = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, ".//div[(@class='ssmp-content')]//div[(@class='ssmp-content')]//video"))) #.//div[(@class='text-element')]//a
    driver.execute_script("argmunets[0].volume -= 0.1")
    time.sleep(2)
    driver.execute_script("arguments[0].muted = true;", video_el)
    print("video muted")
    time.sleep(5)
except Exception as e:
    print(e)

#video ad

try:
    driver.implicitly_wait(2)
    live_ad = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CLASS_NAME, "ssmp-content")))
    live_ad.click()
    unpause = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CLASS_NAME, "video")))
    unpause.click()
except Exception as e:
    try:
       iframe = driver.execute_script("arguments[0].click();", driver.find_element(By.ID, "video-1069-cbf9b899d96914a95bef5a913765eab6-poster"))
       driver.switch_to.frame(iframe)
       iframe.click()
       driver.switch_to.default_content()
    except Exception as z:
        print("We're returning the error", z)
    print(e)

# if check_url == live_page_url:
#     checks += 1
# driver.execute_script("window.scrollTo(0, 0);")
# live_pause = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CLASS_NAME, "ssmp-poster")))
# if check_url != live_page_url:
#     checks += 1

#check that radio is accessible

# driver.switch_to.default_content()
# live_btn_wrapper = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.CLASS_NAME, "selector-wrapper")))
# driver.execute_script("arguments[0].scrollIntoView(true)", live_btn_wrapper)
# radio_button = live_btn_wrapper.find_elements(By.XPATH, "./*[last()]")[-1]
# # driver.execute_script("arguments[0].scrollIntoView(true)", radio_button)
# radio_button.click()
# radio_el = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CSS_SELECTOR, "a[href*='https://tunein.com/station/?stationid=310252&utm_medium=referral&utm_content=s310252&utm_source=geminiEmbedArt&st=32']")))
# driver.implicitly_wait(10)
# radio_el.click()

print(checks, "check(s) have passed.")

#test comments
time.sleep(6)
# comments_wrapper = WebDriverWait(driver, 10).until(EC((By.CLASS_NAME, "comments-wrapper")))
# driver.execute_script("arguments[0].scrollIntoView(true)", comments_wrapper)
comments_text = WebDriverWait(driver, 20).until(EC.visibility_of_element_located((By.CLASS_NAME, "vf-content-editor-input")))
# driver.execute_script("arguments[0].scrollIntoView(true)", comments_text)
comments_text.send_keys("Interesting")
# comments_submit = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.CLASS_NAME, "vf-content-editor-actions__submit")))
comments_submit = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.CSS_SELECTOR, "button[data-test*='vf-conversations-new-comment-post-button']")))
comments_submit.click()
# comments_submit.click()
driver.implicitly_wait(5)
try:
    # print("waiting for piano")
    # req = requests.get(url)
    # if req.status_code == 200:
    #     soup = BeautifulSoup(req.json(), "html.parser")
    #     piano_iframe = soup.find("tp-iframe-wrapper")
    #     print(piano_iframe.text(), "my_iframe")
    print("attempting login")
    # login_frame = WebDriverWait(driver, 20).until(EC.visibility_of_element_located((By.CLASS_NAME, 'tp-modal')))
    backdrop = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.CLASS_NAME, "tp-backdrop")))

    print(backdrop, "backdrop")
    tp_modal = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.CLASS_NAME, "tp-modal")))
    print(tp_modal, "tp_modal")
    login_frame = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.CLASS_NAME, 'tp-iframe-wrapper')))
    print("modal found")
    print("login_frame loaded")
    driver.switch_to.frame(login_frame)
    print("login_frame acquired")
    email_field = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(((By.CSS_SELECTOR, "input[name*='email']"))))
    print(email_field, "email_field")
    print("email_field found")
    email_field.send_keys("davisjamal647@gmail.com")
    print("email entered")
    pw_field = driver.find_element((By.CSS_SELECTOR, "input[name*='password']"))
    pw_field.send_keys("arKonus1172")
    pw_field.send_keys(Keys.ENTER)
    driver.switch_to.default_content()
except Exception as e:
    print("an error has arisen", e)
    print(e.__cause__)
    print(e.__traceback__)
    print(type(e))
