import subprocess
import selenium
import webdriver_manager
import dotenv

prompt = "Generate a Python function that prints hello"

result = subprocess.run(
    ["ollama", "run", "mistral"],
    input=prompt,
    text=True,
    capture_output=True
)

print(result.stdout)
print("All imports OK")

