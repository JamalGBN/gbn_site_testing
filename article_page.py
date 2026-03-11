from selenium import webdriver
from bs4 import BeautifulSoup
import requests
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import TimeoutException
import time
import csv

test_cases = {"When user clicks on an article, they should be taken to the expected destination": "",
              "Section the article belongs to should appear in the url":"",
              "User can go back from the article page": "",
              "The full article headline should be shown": "",
              "Lead image/video should have a caption": "",
              "Video should play after ads are skipped":"",
              "Video should play":""
              }

print(test_cases, "cases")

url = "https://www.gbnews.com/travel/"

req = requests.get(url)

# driver = webdriver.Firefox()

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
        time.sleep(5)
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

def refresh_dom():
    WebDriverWait(driver, 10).until(EC.url_to_be(url))

    articles = WebDriverWait(driver, 10).until(EC.visibility_of_all_elements_located((By.CLASS_NAME, "widget__headline-text")))
    return articles

bypass_iframe()
bypass_dismissable()
bypass_push()
click_breaking()

# articles = WebDriverWait(driver, 10).until(EC.presence_of_all_elements_located((By.CLASS_NAME, "widget__headline-text")))
# print("all articles", articles)
# print(" ")
# print("article", articles[0])
# print("el", articles[0].text)
# print("el", articles[0].get_attribute("outerHTML"))
WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.CLASS_NAME, "widget__headline-text"))
)
articles = WebDriverWait(driver, 20).until(EC.visibility_of_all_elements_located((By.CLASS_NAME, "widget__headline-text")))

# articles = driver.find_elements(By.CLASS_NAME, "widget__headline-text")
# articles = WebDriverWait(driver, 10).until(
#     lambda d: [el for el in d.find_elements(By.CLASS_NAME, "widget__headline-text") if el.is_displayed()]
# )
# print("articles", articles)
# print("articles 1", articles[0])
# visible_articles = [a for a in articles if a.is_displayed()]
# print("visibile articles 1", visible_articles[0])

# print(f"{len(visible_articles)} visible articles found")

# if not visible_articles:
#     raise Exception("No visible articles found — page may have delayed rendering")

# Example: click first article
print(len(articles), " articles on this page")
parent = articles[2].find_element(By.XPATH, "..")

outer = parent.get_attribute("outerHTML")
print(outer, "attr")

articles[0].click()

time.sleep(3)

bypass_dismissable()
bypass_push()

curr_url = driver.current_url

print("your url", curr_url)

if "travel" in curr_url:
    print("section is correct")
    for key in test_cases:
        if key == "When user clicks on an article, they should be taken to the expected destination":
            test_cases[key] = "pass"
        if key == "Section the article belongs to should appear in the url":
            test_cases[key] = "pass"
    print(test_cases, "test_cases")

driver.back()
print(curr_url, url)
if curr_url == url:
        for key in test_cases:
            if key == "User can go back from the article page":
                test_cases[key] = "pass"

bypass_dismissable()
bypass_push()

print("attempting to click article two")

time.sleep(3)

articles = refresh_dom()

articles[0].click()

try:
    print("checking headline")
    check_headline = WebDriverWait(driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//div[@class='main-post__top--headline'].//span[@class='widget__headline-text']")))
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

    print("primis player play btn")

    def is_video_playing(driver, video):
        return driver.execute_script("""
            return arguments[0].currentTime > 0 &&
                !arguments[0].paused &&
                !arguments[0].ended &&
                arguments[0].readyState > 2;
        """, video)
    def primis_present(driver):
        return driver.execute_script("""
            return document.querySelector('.primisPlayerContainerDiv') !== null;
        """)
    def primis_ad(driver):
        return driver.execute_script("""
            return document.querySelector('#adBreakDiv') !== null;
                                     """)
    
    def get_ad_display(driver):
        return driver.execute_script("var ad = document.querySelector('#adBreakDiv'); return ad ? window.getComputedStyle(ad).display : 'none';")

    try:
        primis_wrapper = WebDriverWait(driver, 5).until(
            EC.presence_of_element_located((By.CLASS_NAME, "primisPlayerContainerDiv"))
        )
        primis_present(driver)
        print("Primis container present")
    except TimeoutException:
        print("Primis container not present (safe)")

    # ad_div = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, "adBreakDiv")))

    ad_div = primis_ad(driver)

    print("ad_div", ad_div)

    if (ad_div):

    

        ad_display = get_ad_display(driver)

    print("ad_display: ", ad_display)

    if ad_display != "none":

        try: 
            print("trying to skip ad")
            skip_btn = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, "skipBtn")))

            skip_btn.click()

            print("skip_btn clicked")

            # iframe = WebDriverWait(driver, 5).until(EC.element_to_be_clickable((By.CSS_SELECTOR, '')))

            # driver.switch_to.frame("iframe")

            video_player = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.TAG_NAME, "video")))

            print("video_player present")

            # play_btn = WebDriverWait(driver, 5).until(EC.element_to_be_clickable((By.ID, "playBtn")))

            # play_btn.click()

            WebDriverWait(driver, 10).until(
                lambda d: is_video_playing(d, video_player)
            )

            driver.switch_to.default_content()

            print("Video is playing")

            for key in test_cases:
                if key == "Video should play after ads are skipped":
                    test_cases[key] = "pass"
        except Exception as e:
            print(e)
    else:
        video_player = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.TAG_NAME, "video")))

        print("video_player present")

        # play_btn = WebDriverWait(driver, 5).until(EC.element_to_be_clickable((By.ID, "playBtn")))

        # play_btn.click()

        WebDriverWait(driver, 10).until(
            lambda d: is_video_playing(d, video_player)
        )

        driver.switch_to.default_content()

        print("Video is playing")
        for key in test_cases:
            if key == "Video should play after ads are skipped":
                test_cases[key] = "pass"

    # video_thumb = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.XPATH, "*.//div[(@class='ssmp-poster')]//img")))
    # thumb_width = int(video_thumb.get_attribute("width"))
    # thumb_height = int(video_thumb.get_attribute("height"))

    # parent_container = video_thumb.find_element(By.XPATH, "..")
    # parent_width = parent_container.size["width"]
    # parent_height = parent_container.size["height"]

    # if thumb_width > parent_width or thumb_height > parent_height:
    #     print("image is not stretched")

except Exception as e:
    print(e)
    # for key in test_cases:
    #     if key == "Video should play after ads are skipped":
    #         test_cases[key] = ""

fields = test_cases.keys()



filename = "article_testcases.csv"

with open(filename, "w") as csvfile:
    writer = csv.DictWriter(csvfile, fieldnames=fields)

    writer.writeheader()

    writer.writerow(test_cases)