import os
import random
import string
from datetime import datetime
from urllib.parse import urlparse

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select


def wait_for_main_page(driver, wait):
    wait.until(lambda d: d.execute_script("return document.readyState") == "complete")


def select_main_tab(driver, wait, tab_name: str):
    tab = wait.until(
        EC.presence_of_element_located((By.XPATH, "//a[@title='" + tab_name + "']"))
    )
    driver.execute_script("arguments[0].click();", tab)


def wait_for_object_record_list(driver, wait, plural_object_name: str):
    wait.until(
        EC.presence_of_element_located(
            (
                By.XPATH,
                "//button[@title='Select a List View: " + plural_object_name + "']",
            )
        )
    )


def select_list_view(driver, wait, plural_object_name: str, list_view: str):
    wait.until(
        EC.element_to_be_clickable(
            (
                By.XPATH,
                "//button[@title='Select a List View: " + plural_object_name + "']",
            )
        )
    ).click()

    wait.until(
        EC.presence_of_element_located(
            (By.XPATH, "//span[normalize-space()='" + list_view + "']")
        )
    )
    wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//span[normalize-space()='" + list_view + "']")
        )
    ).click()


def select_record_from_list_view(driver, wait, object_name: str, record_name: str):
    record = wait.until(
        EC.presence_of_element_located(
            (By.XPATH, "//table//a[normalize-space()='" + record_name + "']")
        )
    )
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", record)
    wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//table//a[normalize-space()='" + record_name + "']")
        )
    )
    driver.execute_script("arguments[0].click();", record)
    wait.until(lambda d: "/lightning/r/" + object_name + "/" in d.current_url)
    wait.until(EC.presence_of_element_located((By.XPATH, "//h1//slot")))


def select_sub_tab(driver, wait, tab_name: str, tab_active_value: str):
    wait.until(
        EC.presence_of_element_located(
            (By.XPATH, f"//li[@data-label='{tab_name}']")
        )
    )
    # Reintentar click varias veces (Lightning re-render protection)
    for _ in range(5):
        try:
            tab = driver.find_element(By.XPATH, f"//a[@data-label='{tab_name}' and @role='tab']")
            driver.execute_script("arguments[0].click();", tab)
            break
        except StaleElementReferenceException:
            time.sleep(0.5)
    wait.until(
        EC.presence_of_element_located(
            (
                By.XPATH,
                "//a[@data-tab-value='"
                + tab_active_value
                + "' and @aria-selected='true']",
            )
        )
    )


def get_field_value(driver, wait, object_name: str, field_name: str) -> str:
    name_field = wait.until(
        EC.presence_of_element_located(
            (
                By.XPATH,
                "//div[@data-target-selection-name='sfdc:RecordField."
                + object_name
                + "."
                + field_name
                + "']//lightning-formatted-text",
            )
        )
    )
    return name_field.text.strip()


_SCREENSHOT_INDEX = 0


def _screenshot_path(feature_name: str, index: int) -> str:
    directory = os.path.join("results", feature_name, "screenshots")
    os.makedirs(directory, exist_ok=True)
    return os.path.join(directory, f"{feature_name}_{index}.png")


def screenshot_complete(driver):
    global _SCREENSHOT_INDEX
    feature_name = os.getenv("FEATURE_NAME") or "feature"
    safe_name = feature_name.replace(" ", "_")
    driver.save_screenshot(_screenshot_path(safe_name, _SCREENSHOT_INDEX))
    _SCREENSHOT_INDEX += 1


def navigate_to_app(driver, wait, app_name: str):
    if app_name == "Custom_Sales":
        wait.until(lambda d: d.execute_script("return document.readyState") == "complete")
        current = driver.current_url
        parsed = urlparse(current)
        base = f"{parsed.scheme}://{parsed.netloc}"
        driver.get(base + "/lightning/app/06mKc000000MeYVIA0")


def create_new_opportunity(driver, wait):
    new_button = wait.until(
        EC.element_to_be_clickable(
            (
                By.XPATH,
                "//li[@data-target-selection-name='sfdc:StandardButton.Opportunity.New']//a",
            )
        )
    )
    driver.execute_script("arguments[0].click();", new_button)

    wait.until(
        EC.presence_of_element_located((By.XPATH, "//h2[contains(text(),'New Opportunity')]"))
    )

    today = datetime.today().strftime("%m/%d/%Y")

    close_date_input = wait.until(
        EC.presence_of_element_located((By.XPATH, "//input[@name='CloseDate']"))
    )
    close_date_input.clear()
    close_date_input.send_keys(today)

    random_suffix = "".join(
        random.choices(string.ascii_lowercase + string.digits, k=5)
    )
    opportunity_name = f"test-{random_suffix}"

    name_input = wait.until(
        EC.presence_of_element_located((By.XPATH, "//input[@name='Name']"))
    )
    name_input.clear()
    name_input.send_keys(opportunity_name)

    stage_button = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//button[@aria-label='Stage']"))
    )
    stage_button.click()

    prospecting_option = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//lightning-base-combobox-item//span[text()='Prospecting']")
        )
    )
    prospecting_option.click()

    save_button = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//button[@name='SaveEdit']"))
    )
    driver.execute_script("arguments[0].click();", save_button)

    wait.until(
        EC.invisibility_of_element_located(
            (By.XPATH, "//div[contains(@class,'modal-container')]")
        )
    )

    wait.until(
        EC.presence_of_element_located(
            (By.XPATH, "//span[contains(@class,'slds-path__title')]")
        )
    )


def close_won_current_opportunity(driver, wait):
    closed_path = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//span[contains(@class,'slds-path__title') and text()='Closed']")
        )
    )
    driver.execute_script("arguments[0].click();", closed_path)

    select_closed_stage = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//span[text()='Select Closed Stage']"))
    )
    driver.execute_script("arguments[0].click();", select_closed_stage)

    wait.until(
        EC.presence_of_element_located((By.XPATH, "//select[contains(@class,'select')]"))
    )

    dropdown = wait.until(
        EC.presence_of_element_located((By.XPATH, "//select[contains(@class,'select')]"))
    )
    Select(dropdown).select_by_visible_text("Closed Won")

    save_button = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//span[text()='Save']/ancestor::button"))
    )
    driver.execute_script("arguments[0].click();", save_button)

    wait.until(
        EC.presence_of_element_located(
            (
                By.XPATH,
                "//span[contains(@class,'slds-path__stage-name') and text()='Closed Won']",
            )
        )
    )


def wait_for_modal(driver, wait):
    try:
        wait.until(
            EC.invisibility_of_element_located(
                (By.XPATH, "//div[contains(@class,'toastContainer')]")
            )
        )
    except TimeoutException:
        pass
    try:
        wait.until(
            EC.invisibility_of_element_located(
                (By.XPATH, "//div[contains(@class,'modal-container')]")
            )
        )
    except TimeoutException:
        pass  
    try:
        wait.until(
            EC.invisibility_of_element_located(
                (By.XPATH, "//lightning-spinner")
            )
        )
    except TimeoutException:
        pass
    wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, "//h1")
        )
    )
    wait.until(
        EC.presence_of_element_located(
            (By.XPATH, "//span[contains(@class,'slds-path__title')]")
        )
    )
