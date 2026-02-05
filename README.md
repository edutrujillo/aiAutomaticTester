# Gherkin to Selenium AI (Local)

This project converts Gherkin feature files into executable Selenium tests
using a local LLM (via Ollama).

## Flow

Gherkin (.feature)
→ Local LLM
→ Python Selenium script (headless)
→ Execution
→ Screenshot + result

## Goals

- No cloud LLMs
- Headless Selenium
- Salesforce login testing
- Community-driven step evolution
