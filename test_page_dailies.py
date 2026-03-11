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

input_field.send_keys(("jamal.davis+testgbnno@gbnews.uk"))
# pw_field = driver.find_element(By.CSS_SELECTOR, "input[name*='password']")
# pw_field = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.CSS_SELECTOR, "input[name*='password']")))
pw_field = driver.find_element(By.CSS_SELECTOR, "input[type='password']")
pw_field.send_keys(("test123"))
pw_field.send_keys(Keys.ENTER)

# pw_field.send_keys(Keys.ENTER)
print("Logged in")
time.sleep(5)
print("operation success")
# profile_icon = driver.find_element(By.ID, "accountToggleLink")
# print(profile_icon)

driver.get("https://www.gbnews.com/royal/?ce=1&debugld=stickybtest")

def do_poll(iterator):

    articles = WebDriverWait(driver, 20).until(EC.visibility_of_all_elements_located((By.CLASS_NAME, "widget__headline-text")))

    articles[iterator].click()

    time.sleep(4)

    bypass_dismissable()

    like_button = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, "article-like-button")))

    driver.execute_script("arguments[0].scrollIntoView(true);", like_button)

    like_button.click()

    bypass_dismissable()

    time.sleep(3)

    related_se = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.CLASS_NAME, "all-related-sections")))

    driver.execute_script("arguments[0].scrollIntoView(true);", related_se)

    bypass_dismissable()

    time.sleep(3)

    share_button = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, "article-share-button")))

    driver.execute_script("arguments[0].scrollIntoView(true);", share_button)

    share_button.click()

    bypass_dismissable()

    time.sleep(3)

all_articles = WebDriverWait(driver, 20).until(EC.presence_of_all_elements_located((By.CLASS_NAME, "widget__headline-text")))

total_articles = len(all_articles)

for i in range(15):
    do_poll(i)
    driver.get("https://www.gbnews.com/royal/?ce=1&debugld=stickybtest")

print("operation done")


