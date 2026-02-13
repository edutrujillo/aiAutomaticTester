import json
import urllib.request

OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_MODEL = "qwen2.5:7b"  # o mixtral

PROMPT_TEMPLATE = """
You are an expert QA automation engineer specialized in Salesforce Lightning UI.

Convert the following Gherkin into the body of this function:

def flow(driver, wait):

Strict Rules:

- Use Selenium 4 syntax only.
- Use ONLY these locator types:
    By.XPATH
    By.CSS_SELECTOR
    By.ID
- To select list view options use:
    (By.XPATH, "//span[normalize-space()='LIST_NAME']")
- Never invent new By constants.
- Never use By.TYPE.
- Never use time.sleep.
- Never create helper functions.
- Do NOT generate driver setup.
- Do NOT generate imports.
- Do NOT generate main().
- Do NOT redefine the function.
- Do NOT write: def flow(...)
- Output ONLY valid Python code.
- Generate ONLY the statements that go inside the function.
- No markdown.
- No explanations.
- No comments.

Interaction Rules:

- Every interaction must use:
    wait.until(EC.element_to_be_clickable((By.XPATH, "value"))).click()
    OR
    wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "value"))).click()
    OR
    wait.until(EC.element_to_be_clickable((By.ID, "value"))).click()

- Never call driver.find_element directly for clickable elements.
- Always wait before clicking.

Salesforce Lightning Rules:

- Accounts tab must use:
    (By.XPATH, "//one-app-nav-bar-item-root[@data-id='Account']//a")

- List View selector button contains title:
    "Select a List View: Accounts"

- After opening List View selector, select option by visible text.

- Records inside tables must use:
    //table//a[normalize-space()='value']

- Do NOT generate absolute XPath.
- Do NOT use positional indexes like /div[2]/div[1].
- Prefer stable attributes like data-id.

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
    prompt = PROMPT_TEMPLATE.format(gherkin=gherkin_text)
    return _call_ollama(prompt)
