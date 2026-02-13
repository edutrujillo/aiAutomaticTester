from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from dotenv import load_dotenv
import os
import subprocess

def create_driver():
    load_dotenv("env/.env")

    options = webdriver.ChromeOptions()
    #options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")

    prefs = {"profile.default_content_setting_values.notifications": 2}
    options.add_experimental_option("prefs", prefs)

    driver = webdriver.Chrome(options=options)
    org_name = os.getenv("ORG_NAME")
    output = subprocess.check_output(
        ["sf", "org", "open", "--target-org", org_name, "--url-only"],
        text=True,
    ).strip()
    login_url = output.split()[-1]
    driver.get(login_url)

    return driver

def run_test(flow_function):
    driver = create_driver()
    wait = WebDriverWait(driver, 30)
    feature_name = os.getenv("FEATURE_NAME") or "feature"
    os.makedirs(os.path.join("results", feature_name, "screenshots"), exist_ok=True)

    try:
        flow_function(driver, wait)
        driver.quit()
        return True
    except Exception as e:
        driver.save_screenshot(
            os.path.join("results", feature_name, "screenshots", "failure.png")
        )
        driver.quit()
        print(f"Test error: {e}")
        return False
