import os
from llm.prompt import generate_flow

FEATURES_DIR = "features"
GENERATED_DIR = "generated"


TEMPLATE_HEADER = """from runner.driver_template import run_test
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

def flow(driver, wait):
"""

TEMPLATE_FOOTER = """

if __name__ == '__main__':
    run_test(flow)
"""


def generate_from_feature(feature_path):
    with open(feature_path, "r") as f:
        gherkin = f.read()

    flow_body = generate_flow(gherkin)

    # Indent body correctly
    indented_body = "\n".join("    " + line for line in flow_body.splitlines())

    file_name = os.path.basename(feature_path).replace(".feature", ".py")
    output_path = os.path.join(GENERATED_DIR, file_name)

    with open(output_path, "w") as f:
        f.write(TEMPLATE_HEADER)
        f.write(indented_body)
        f.write(TEMPLATE_FOOTER)

    print(f"Generated: {output_path}")


def main():
    if not os.path.exists(GENERATED_DIR):
        os.makedirs(GENERATED_DIR)

    for file in os.listdir(FEATURES_DIR):
        if file.endswith(".feature"):
            generate_from_feature(os.path.join(FEATURES_DIR, file))


if __name__ == "__main__":
    main()
