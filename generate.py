import os
from llm.prompt import generate_flow

FEATURES_DIR = "features"
GENERATED_DIR = "generated"


TEMPLATE_HEADER = """import os
from runner.driver_template import run_test
from runner.sf_lib import (
    close_won_current_opportunity,
    create_new_opportunity,
    get_field_value,
    navigate_to_app,
    screenshot_complete,
    select_list_view,
    select_main_tab,
    select_record_from_list_view,
    select_sub_tab,
    wait_for_main_page,
    wait_for_object_record_list,
    wait_for_modal,
)
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

def flow(driver, wait):
"""

TEMPLATE_FOOTER = """

if __name__ == '__main__':
    try:
        os.environ["FEATURE_NAME"] = os.path.splitext(os.path.basename(__file__))[0]
        success = run_test(flow)
        result_dir = os.path.join("results", os.environ["FEATURE_NAME"])
        result_path = os.path.join(result_dir, f"{os.environ['FEATURE_NAME']}.result")
        os.makedirs(result_dir, exist_ok=True)
        if success:
            with open(result_path, "w") as f:
                f.write("PASS\\n")
            print("TEST RESULT: PASS")
            raise SystemExit(0)
        with open(result_path, "w") as f:
            f.write("FAIL\\n")
        print("TEST RESULT: FAIL")
        raise SystemExit(1)
    except Exception as e:
        result_dir = os.path.join("results", os.environ["FEATURE_NAME"])
        result_path = os.path.join(result_dir, f"{os.environ['FEATURE_NAME']}.result")
        os.makedirs(result_dir, exist_ok=True)
        with open(result_path, "w") as f:
            f.write("FAIL\\n")
        print(f"Unhandled error: {e}")
        print("TEST RESULT: FAIL")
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
