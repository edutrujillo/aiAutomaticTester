import json
import os
import urllib.request


OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_MODEL = "mistral"
ENV_FILE = os.path.join("env", ".env")


def _call_ollama(prompt: str) -> str:
    payload = {
        "model": OLLAMA_MODEL,
        "prompt": prompt,
        "stream": False,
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
            "You are an expert QA automation engineer. "
            "Convert the following Gherkin feature into a runnable Python Selenium 4 test.\n\n"

            "Strict rules:\n"
            "- Use Selenium 4 syntax ONLY\n"
            "- NEVER use deprecated methods such as find_element_by_*\n"
            "- Always use driver.find_element(By.<TYPE>, value)\n"
            "- Always import: from selenium.webdriver.common.by import By\n"
            "- Use headless Chrome\n"
            "- Set window size to 1920x1080\n"
            "- Take screenshots using driver.save_screenshot(...)\n"
            "- DO NOT use PIL, Pillow, or Image\n"
            "- DO NOT add extra dependencies\n"
            "- If any step fails, take a screenshot before raising the error\n"
            "- Output ONLY valid Python code\n"
            "- No explanations, no comments, no markdown\n\n"

            "Salesforce login page specifics:\n"
            "- Username field: id='username'\n"
            "- Password field: id='password'\n"
            "- Login button: id='Login'\n"
            "- Do NOT use data-testid selectors\n"
            "- Prefer By.ID selectors\n\n"

            "Environment variables:\n"
            "- Use placeholders {{ENV:SALESFORCE_USERNAME}}, {{ENV:SALESFORCE_PASSWORD}}, "
            "{{ENV:SALESFORCE_LOGIN_URL}}, {{ENV:BROWSER}}\n"
            "- Never hardcode credentials or URLs\n\n"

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
