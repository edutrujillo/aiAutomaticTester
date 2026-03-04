# Salesforce UI Helper Library

This library provides small, stable helpers for Salesforce Lightning UI flows.
It is designed to be called from generated Selenium flows so the prompt can
refer to named functions instead of repeating fragile locator logic.

Functions (from `runner/sf_lib.py`):

- `wait_for_main_page(driver, wait)`
  Waits until the page is fully loaded using `document.readyState == "complete"`.

- `select_main_tab(driver, wait, tab_name)`
  Clicks a top navigation tab by `title` using a JavaScript click for stability.

- `wait_for_object_record_list(driver, wait, plural_object_name)`
  Waits for the List View selector button for a given object (plural name).
  Use the plural label shown in Salesforce, for example "Accounts".

- `select_list_view(driver, wait, plural_object_name, list_view)`
  Opens the List View selector and selects the list view by visible text.
  The first argument is the plural object name (for example "Accounts").

- `select_record_from_list_view(driver, wait, object_name, record_name)`
  Clicks a record link in the table, waits for the Lightning record URL, then
  waits for the record header to be present.

- `select_sub_tab(driver, wait, tab_name, tab_active_value)`
  Clicks a record sub-tab by its label using JavaScript, then waits for the
  tab to be selected.

- `get_field_value(driver, wait, object_name, field_name)`
  Returns the text value for a record field using the Salesforce
  `data-target-selection-name` locator.

- `screenshot_complete(driver)`
  Saves a full-page screenshot to `results/screenshots/` using the feature name
  as a prefix and an auto-incremented suffix starting at 0.

- `navigate_to_app(driver, wait, app_name)`
  Navigates directly to a Lightning app by name. For `Custom_Sales`, it opens
  `/lightning/app/06mKc000000MeYVIA0`.

- `create_new_opportunity(driver, wait)`
  Creates a new Opportunity using the standard modal flow and saves it.

- `close_won_current_opportunity(driver, wait)`
  Sets the current Opportunity stage to "Closed Won" via the Path UI and saves.

- `wait_for_modal(driver, wait)`
  Waits for the Lightning modal container to disappear.
