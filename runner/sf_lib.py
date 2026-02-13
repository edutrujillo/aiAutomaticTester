import os
from urllib.parse import urlparse

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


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
    details_tab = wait.until(
        EC.presence_of_element_located((By.XPATH, "//a[@data-label='" + tab_name + "']"))
    )
    driver.execute_script("arguments[0].click();", details_tab)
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
