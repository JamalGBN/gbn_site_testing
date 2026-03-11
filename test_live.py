from selenium import webdriver
from bs4 import BeautifulSoup
import requests
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import time

from selenium.webdriver.chrome.options import Options

options = Options()

# 1. This tells Chrome to stop being so chatty in the console
options.add_experimental_option('excludeSwitches', ['enable-logging'])

# 2. Disable notifications (this often stops the GCM registration attempt)
options.add_argument("--disable-notifications")

# 3. Optional: Run in 'headless' if you don't need to see the window
# options.add_argument("--headless=new") 



url = "https://www.gbnews.com/"

req = requests.get(url)

# driver = webdriver.Chrome(options=options)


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
        popup = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CLASS_NAME, "pw-subscribe-popup-button")))
        popup.click()
    except Exception as e:
        print(e) 

def get_video_points():
    try:
        video_container = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.CLASS_NAME, "simplestream-holder")))
        driver.execute_script("arguments[0].scrollIntoView(true);", video_container)
        video_container.click()
        try:
            ad_selector = (By.CSS_SELECTOR, "iframe[title='Advertisement']")
            ad_iframe = WebDriverWait(driver, 5).until(EC.presence_of_element_located(ad_selector))
            print("Ad detected.")
            driver.switch_to.frame(ad_iframe)
            try:
                time.sleep(2)
                skip_btn = WebDriverWait(driver, 7).until(
                    EC.element_to_be_clickable((By.CLASS_NAME, "skip-button-container"))
                )
                skip_btn.click()
                print("Ad skipped manually.")
            except Exception as e:
                print("No skip button found (Unskippable or loading...).")
            
            driver.switch_to.default_content()
        except Exception as e:
            print(e)
        time.sleep(30)
        time.sleep(10)
    except Exception as e:
        print(e)
driver.implicitly_wait(3)
bypass_iframe()
bypass_dismissable()
bypass_push()

login_icon = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CLASS_NAME, "login-link")))
login_icon.click()

piano_wrapper = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.CLASS_NAME, "tp-iframe-wrapper")))
print(piano_wrapper, "piano_wrapper")
soup = BeautifulSoup(driver.page_source, features="html.parser")

parent_frame = soup.find_all('iframe', src=lambda s: '')

# id = soup.find_all('iframe', src=lambda s: 'auth.gbnews.com' in s)
# if id:
#     print(id)
# else:
#     print("no matching frame")

iframes = [
    iframe for iframe in soup.find_all('iframe')
    if 'auth.gbnews.com' in (iframe.get('src') or '')
]

if (iframes):
    id = iframes[0].get('id')
else:
    id = None


iframe = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, id)))

driver.switch_to.frame(iframe)

input_field = driver.find_element(By.CSS_SELECTOR, "input[name*='email']")

input_field.send_keys(("davisjamal647@gmail.com"))
# pw_field = driver.find_element(By.CSS_SELECTOR, "input[name*='password']")
# pw_field = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.CSS_SELECTOR, "input[name*='password']")))
pw_field = driver.find_element(By.CSS_SELECTOR, "input[type='password']")
pw_field.send_keys(("arkonus117"))
pw_field.send_keys(Keys.ENTER)

# pw_field.send_keys(Keys.ENTER)
print("Logged in")
time.sleep(5)
print("operation success")
# profile_icon = driver.find_element(By.ID, "accountToggleLink")
# print(profile_icon)

driver.get("https://www.gbnews.com/?ce=1&debugld=stickybtest")
# live_btn = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CLASS_NAME, "live--channel__active")))
try:
    # live_btn = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CSS_SELECTOR, "a.live--channel__active")))
    print("attempting live")
    live_btn = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.CSS_SELECTOR, "a.live--channel__active")))
    print("live")
    driver.execute_script("arguments[0].scrollIntoView(true);", live_btn)
    live_btn.click()
    print("live button clicked")
    time.sleep(5)
    # video_container = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.CSS_SELECTOR, "img[src='https://mm-dev.simplestream.com/ssmp/ssai-tests/hls.js/ssmp-play.png']")))

    for i in range(18):
        time.sleep(3)
        get_video_points()
        time.sleep(5)
        driver.refresh()

    time.sleep(5)
except Exception as e:
    print(e)
    

