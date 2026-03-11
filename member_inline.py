from selenium import webdriver
from bs4 import BeautifulSoup
import requests
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import time

url = "https://www.gbnews.com/opinion/joe-biden-fear-alienating-radical-left-kept-him-from-demonstrating-leadership-might-cost-him-election?dp=1775-art"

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

#https://buy-eu.piano.io/checkout/offer/show?displayMode=inline&containerSelector=%23piano-lock&templateId=OTCEBVZFIO73&offerId=OFAHDANED6XG&formNameByTermId=%7B%7D&hideCompletedFields=true&showCloseButton=false&checkoutFlowId=CFCNFAA2BYP4&experienceActionId=showOffer1U8D1WCY876A8&experienceId=EX1BHO8K7XQE&widget=offer&iframeId=offer-0-n8sTA&url=https%3A%2F%2Fwww.gbnews.com%2Fopinion%2Fjoe-biden-fear-alienating-radical-left-kept-him-from-demonstrating-leadership-might-cost-him-election%3Fdp%3D1775-art&parentDualScreenLeft=-7&parentDualScreenTop=-7&parentWidth=1536&parentHeight=739&parentOuterHeight=838&aid=6N1iEZE6pe&customVariables=%7B%7D&browserId=lwgipcjda6pxasj8&pianoIdUrl=https%3A%2F%2Fauth.gbnews.com%2Fid%2F&pianoIdStage=&userProvider=piano_id&userToken=&customCookies=%7B%7D&hasLoginRequiredCallback=true&initMode=context&requestUserAuthForLinkedTerm=true&initTime=8308&logType=offerShow&width=824.183349609375&_qh=632ac77c0e

try:
    bypass_dismissable()
    bypass_push()
    piano = WebDriverWait(driver, 10).until(EC.visibility_of_all_elements_located((By.ID, 'piano-lock')))
    if piano:
        driver.execute_script("arguments[0].scrollIntoView(true)", piano[0])
        print("piano element scrolled to view")
        print(piano[0])
        #piano_inline = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.CSS_SELECTOR, 'iframe[src*="https://buy-eu.piano.io/checkout/template/cacheableShow?aid=6N1iEZE6pe&templateId=OTW94IG2UUXJ&offerId=fakeOfferId&experienceId=EX1BHO8K7XQE&iframeId=offer_861e410d55471d9fc1c2-0&displayMode=inline&pianoIdUrl=https%3A%2F%2Fauth.gbnews.com%2Fid%2F&widget=template&url=https%3A%2F%2Fwww.gbnews.com"]')))
        # piano_inline = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.CSS_SELECTOR, 'iframe[src*="https://buy-eu.piano.io/checkout/offer/show?displayMode=inline&containerSelector=%23piano-lock&templateId=OTCEBVZFIO73&offerId=OFAHDANED6XG&formNameByTermId=%7B%7D&hideCompletedFields=true&showCloseButton=false&checkoutFlowId=CFCNFAA2BYP4&experienceActionId=showOffer1U8D1WCY876A8&experienceId=EX1BHO8K7XQE&widget=offer&iframeId=offer-0-lOIrL&url=https%3A%2F%2Fwww.gbnews.com%2Fopinion%2Fjoe-biden-fear-alienating-radical-left-kept-him-from-demonstrating-leadership-might-cost-him-election%3Fdp%3D1775-art&parentDualScreenLeft=-7&parentDualScreenTop=-7&parentWidth=1536&parentHeight=739&parentOuterHeight=838&aid=6N1iEZE6pe&customVariables=%7B%7D&browserId=lwgiyvxee1bqqc7d&pianoIdUrl=https%3A%2F%2Fauth.gbnews.com%2Fid%2F&pianoIdStage=&userProvider=piano_id&userToken=&customCookies=%7B%7D&hasLoginRequiredCallback=true&initMode=context&requestUserAuthForLinkedTerm=true&initTime=6532&logType=offerShow&width=841&_qh=bd3b9e9870"]')))
        # driver.switch_to.frame(piano_inline)
        login_btn = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.CLASS_NAME, 'login-link')))
        login_btn.click()
        # driver.switch_to.default_content()
        login_modal = WebDriverWait(driver, 20).until(EC.visibility_of_element_located((By.CSS_SELECTOR, 'iframe[src*="https://auth.gbnews.com/id/?client_id=6N1iEZE6pe&sender=piano-id-LQJYL&origin=https:%2F%2Fwww.gbnews.com&site=https:%2F%2Fwww.gbnews.com%2Fnews%2Fcornwall-beach-dirtiest-uk-brown-flag-parking-row-porthluney%3Fdp%3D1775-art%26debugld%3Dstickybtest&display_mode=modal&page_view_id=lw6b3ee6a6m6tmoa&browser_id=lw6b325rdc0rut1w&page_title=%27Brown%20flag%20dirtiest%20beach%20in%20UK%27%20sees%20visitors%20fined%20%C2%A3100%20by%20%27Big%20Brother%27&tbc=%7Bkpex%7DDSdnBfVpKWblcKjgSu0pG7mAWl0VCC5dDtgIcauHf-epe9fEf9mE2oziwurmzgxk&content_type=article&lang=en_GB&ga=disabled&screen=login&width=400"]')))
        # print(login_modal, "login_modal")
        print(login_modal, "login_modal")
        # driver.switch_to.frame(login_modal)

        # print("frame swapped")
        # input_field = driver.find_element(By.CSS_SELECTOR, "input[name*='email']")
        # print(input_field, "input_field")
        # input_field.send_keys(("davisjamal647@gmail.com"))
        # pw_field = driver.find_element(By.CSS_SELECTOR, "input[name*='password']")
        # pw_field.send_keys(("arKonus1172"))
        # pw_field.send_keys(Keys.ENTER)   
        print("No ")
except Exception as e:

    print(e)