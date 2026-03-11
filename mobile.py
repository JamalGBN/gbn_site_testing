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


chrome_options = Options()

# Enable Chrome DevTools Protocol (CDP) emulation
chrome_options.add_argument('--window-size=375,812')  # Set viewport size
chrome_options.add_argument('--user-agent="Mozilla/5.0 (iPhone; CPU iPhone OS 13_2 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) CriOS/91.0.4472.77 Mobile Safari/605.1"')  # Set user agen

# Instantiate WebDriver with ChromeDriver and configured Chrome options
driver = webdriver.Chrome(options=chrome_options)

# Navigate to the webpage you want to test
driver.get('https://www.example.com')

# driver = webdriver.Chrome()

driver.get(url)