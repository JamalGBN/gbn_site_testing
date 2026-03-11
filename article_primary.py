from selenium import webdriver
from bs4 import BeautifulSoup
import requests
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import time
import csv
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

# Email configuration
smtp_server = 'smtp.example.com'
smtp_port = 587
smtp_username = 'jamal.davis@gbnews.uk'
smtp_password = ''
from_email = 'jamal.davis@gbnews.uk'
to_email = 'jamal.davis@gbnews.uk'
subject = 'Test Failure Notification'

# Function to send an email
def send_email(subject, body):
    msg = MIMEMultipart()
    msg['From'] = from_email
    msg['To'] = to_email
    msg['Subject'] = subject

    msg.attach(MIMEText(body, 'plain'))

    try:
        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls()
        server.login(smtp_username, smtp_password)
        server.sendmail(from_email, to_email, msg.as_string())
        server.quit()
        print("Email sent successfully")
    except Exception as e:
        print(f"Failed to send email: {e}")

url = "https://www.gbnews.com/latest"

req = requests.get(url)

driver = webdriver.Firefox()

driver.get(url)

driver.maximize_window()
sec_list = ["/news/", "/membership/", "/politics/", "/amercia/", "/royal/", "/money/", "/celebrity/", "/sport/", "/lifestyle/", "/tech/", "/opinion/"]

#dodging the cmp banner

def bypass_iframe():
    try: 
        # iframe = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'iframe[src*="cdn.privacy-mgmt.com"]')))
        iframe = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'iframe[src*="cdn.privacy-mgmt.com"]')))
        #swap to iframe
        driver.switch_to.frame(iframe)
        cmp_accept = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.Sele, 'button.message-button[title="Accept"]')))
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

def check_href():
    bypass_iframe()
    bypass_dismissable()
    bypass_push()
    click_breaking()
    check = 0

    #get the entire list of articles on the latest page and check the href of the first one
    try:
        posts = WebDriverWait(driver, 10).until(EC.visibility_of_all_elements_located((By.CLASS_NAME, "widget__headline-text")))
        latest_url = posts[0].get_attribute("href")
        for i in range(len(sec_list)):
            if sec_list[i] in latest_url:
                print("test passed")
                print(sec_list[i])
                print(latest_url)
                check = 1
        if check != 1:
            print("test failed")
            body = f"The post at '{latest_url}' did contain a primary section."
            # send_email(subject, body)


    except Exception as e:
        print(e)

check_href()
driver.close()

#test edge

driver = webdriver.Edge()
driver.get(url)
check_href()
driver.close()

#test chrome

driver = webdriver.Chrome()
driver.get(url)
check_href()
driver.close()

