from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from dotenv import load_dotenv
import os
import sys

def create_driver():
    load_dotenv("env/.env")

    options = webdriver.ChromeOptions()
    #options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")

    prefs = {"profile.default_content_setting_values.notifications": 2}
    options.add_experimental_option("prefs", prefs)

    driver = webdriver.Chrome(options=options)
    driver.get(os.getenv("LOGIN_URL"))

    return driver

def run_test(flow_function):
    driver = create_driver()
    wait = WebDriverWait(driver, 30)

    try:
        print('at run_test')
        flow_function(driver, wait)
        driver.save_screenshot("results/screenshots/success.png")
        driver.quit()
        sys.exit(0)
    except Exception as e:
        driver.save_screenshot("results/screenshots/failure.png")
        driver.quit()
        sys.exit(1)
