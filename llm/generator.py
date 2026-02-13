import json
import os
import subprocess
import urllib.request


OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_MODEL = "qwen2.5:7b"
ENV_FILE = os.path.join("env", ".env")


def _call_ollama(prompt: str) -> str:
    payload = {
        "model": OLLAMA_MODEL,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0.1,
            "top_p": 0.9
        }   
    }
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        OLLAMA_URL, data=data, headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(req) as resp:
        body = resp.read().decode("utf-8")
    return json.loads(body)["response"].strip()


def _clean_code(text: str) -> str:
    cleaned = text.replace("```python", "").replace("```", "")
    return cleaned.strip()


def _load_env():
    values = {}
    if not os.path.exists(ENV_FILE):
        return values
    with open(ENV_FILE, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            values[key.strip()] = value.strip()
    return values


def _replace_placeholders(code: str, env_values: dict) -> str:
    for key, value in env_values.items():
        code = code.replace(f"{{{{ENV:{key}}}}}", value)
    return code



def _clear_generated():
    if os.path.isdir("generated"):
        for name in os.listdir("generated"):
            if name.endswith(".py"):
                os.remove(os.path.join("generated", name))


def generate():
    _clear_generated()
    env_values = _load_env()
    results = {}
    for name in os.listdir("features"):
        if not name.endswith(".feature"):
            continue
        path = os.path.join("features", name)
        with open(path, "r", encoding="utf-8") as f:
            feature_text = f.read()

        prompt = (
            "You are an expert QA automation engineer specialized in Salesforce Lightning UI automation. "
            "Generate a runnable standalone Python Selenium 4 script from the following Gherkin.\n\n"

            "Requirements:\n"
            "- Use Selenium 4 only\n"
            "- Use WebDriverWait with expected_conditions\n"
            "- Use locator tuples (By.TYPE, 'value')\n"
            "- Do NOT use deprecated methods\n"
            "- Do NOT create helper wrapper functions\n"
            "- Use JavaScript click if normal click fails\n\n"

            "Environment:\n"
            "- Use load_dotenv('env/.env')\n"
            "- Read LOGIN_URL from environment\n"
            "- Never hardcode credentials or URLs\n\n"

            "Browser:\n"
            "- Use Chrome\n"
            "- Add '--headless=new' and '--window-size=1920,1080'\n"
            "- Disable notifications using:\n"
            "  prefs = {'profile.default_content_setting_values.notifications': 2}\n"
            "  options.add_experimental_option('prefs', prefs)\n\n"

            "Lightning behavior:\n"
            "- Wait for Lightning navigation to load\n"
            "- Navigation tabs use one-app-nav-bar-item-root and data-id\n"
            "- List View requires clicking selector button then selecting option by visible text\n"
            "- After selecting list view, wait for table and select record using //table//a[normalize-space()='value']\n"
            "- data-id values are case-sensitive and must match exactly (e.g., 'Account')\n"
            "- When selecting navigation tabs, click the <a> inside one-app-nav-bar-item-root\n\n"


            "Execution:\n"
            "- Include main() function\n"
            "- Include if __name__ == '__main__': main()\n"
            "- Exit 0 on success and 1 on failure\n"
            "- Take screenshot on failure and final screenshot\n"
            "- Output ONLY Python code\n\n"

            "Gherkin:\n"
            f"{feature_text}\n"
        )




        code = _clean_code(_call_ollama(prompt))
        code = _replace_placeholders(code, env_values)
        results[path] = code

        base = os.path.splitext(name)[0]
        output_name = f'generated_{base}.py'
        output_path = os.path.join("generated", output_name)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(code + "\n")

    return 'done'
