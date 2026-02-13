# aiAutomaticTester

Generate and run Salesforce Lightning UI tests from Gherkin feature files using a local Ollama LLM. The output is a runnable Selenium script per feature, driven by a small helper library for stable interactions.

## Project Flow

1. Place `.feature` files in `features/`.
2. Run `python generate.py` to generate Selenium tests in `generated/`.
3. Run a generated script.

## Folder Structure

- `features/` Gherkin feature files.
- `generated/` Generated Python tests (one per feature).
- `llm/` Prompting code for Ollama.
- `runner/` Selenium driver template and helper library.
- `results/` Execution outputs:
  - `results/<featureName>/<featureName>.result`
  - `results/<featureName>/screenshots/<featureName>_0.png`

## Requirements

- Python 3
- Salesforce CLI (`sf`)
- Chrome browser + ChromeDriver
- Ollama running locally with model `qwen2.5:7b`

Install Python deps:

```bash
pip install -r requirements.txt
```

## Environment

Create `env/.env` with at least:

```
ORG_NAME=your_salesforce_org_alias
```

The runner uses `sf org open --target-org <ORG_NAME> --url-only` to get the frontdoor URL.

## Generate Tests

```bash
python generate.py
```

This reads every `.feature` file in `features/` and writes a matching `.py` file to `generated/`.

## Execute Tests

Run a generated file directly:

```bash
python generated/featureName.py
```

Results are written to:

```
results/<featureName>/<featureName>.result
results/<featureName>/screenshots/<featureName>_0.png
```

## Helper Library

The generated flows use helper functions in `runner/sf_lib.py`. See `runner/README.md` for details.
