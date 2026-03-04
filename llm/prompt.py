import json
import urllib.request


def _load_library_readme() -> str:
    try:
        with open("runner/README.md", "r", encoding="utf-8") as f:
            return f.read().strip()
    except FileNotFoundError:
        return ""

OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_MODEL = "qwen2.5:7b"  # o mixtral

PROMPT_TEMPLATE = """
Convert the following Gherkin into the body of this function:

def flow(driver, wait):

Rules:
- Output ONLY valid Python code.
- Generate ONLY the statements that go inside the function.
- The very first character of the response must be Python code.
- No markdown, no explanations, no comments, no extra text.
- Do NOT include code fences or language tags.
- Use ONLY the helper functions from runner.sf_lib.
- Do NOT inline Selenium logic; use the library calls.
- The first line of the flow MUST be:
  wait_for_main_page(driver, wait)
- Map each step "I take a full page screenshot" to one line:
  screenshot_complete(driver)
- Only generate actions that are explicitly present in the Gherkin.
- Do NOT invent extra steps (especially Opportunity creation/close) unless the step text mentions it.
- Map "browse to the app Custom_Sales" to:
  navigate_to_app(driver, wait, "Custom_Sales")
- Map "I create a new opportunity" to:
  create_new_opportunity(driver, wait)
- Map "I close won the current opportunity" to:
  close_won_current_opportunity(driver, wait)
- Map "I wait for the modal to close" to:
  wait_for_modal(driver, wait)
- Map "I should open the sub tab \"Details\" with active value \"detailTab\"" to:
  select_sub_tab(driver, wait, "Details", "detailTab")
- Map "the field \"Stage\" for object \"Opportunity\" should equal \"Closed Won\"" to:
  assert get_field_value(driver, wait, "Opportunity", "StageName") == "ClosedWon"

Available functions and signatures:
- wait_for_main_page(driver, wait)
- navigate_to_app(driver, wait, app_name)
- select_main_tab(driver, wait, tab_name)
- wait_for_object_record_list(driver, wait, plural_object_name)
- select_list_view(driver, wait, plural_object_name, list_view)
- select_record_from_list_view(driver, wait, object_name, record_name)
- select_sub_tab(driver, wait, tab_name, tab_active_value)
- get_field_value(driver, wait, object_name, field_name) -> str
- screenshot_complete(driver)
- create_new_opportunity(driver, wait)
- close_won_current_opportunity(driver, wait)
- wait_for_modal(driver, wait)

Note on plural object names:
- For list views, use the plural label shown in Salesforce (example: "Accounts").

Gherkin:
{gherkin}
"""


def _call_ollama(prompt: str) -> str:
    payload = {
        "model": OLLAMA_MODEL,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0.1
        }
    }

    data = json.dumps(payload).encode("utf-8")

    req = urllib.request.Request(
        OLLAMA_URL,
        data=data,
        headers={"Content-Type": "application/json"}
    )

    with urllib.request.urlopen(req) as resp:
        body = resp.read().decode("utf-8")

    response = json.loads(body)["response"].strip()

    # Limpieza si devuelve markdown
    if response.startswith("```"):
        response = response.split("```")[1]

    return response.strip()


def generate_flow(gherkin_text: str) -> str:
    library_readme = _load_library_readme()
    if library_readme:
        prompt = (
            PROMPT_TEMPLATE.format(gherkin=gherkin_text)
            + "\n\nLibrary Reference:\n"
            + library_readme
            + "\n"
        )
    else:
        prompt = PROMPT_TEMPLATE.format(gherkin=gherkin_text)
    return _call_ollama(prompt)
