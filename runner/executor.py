import html
import os
import shutil
import subprocess


GENERATED_DIR = "generated"
RESULTS_DIR = "results"
SCREENSHOTS_DIR = os.path.join(RESULTS_DIR, "screenshots")


def _list_tests():
    return sorted(
        [
            os.path.join(GENERATED_DIR, name)
            for name in os.listdir(GENERATED_DIR)
            if name.endswith(".py")
        ]
    )


def _clear_results():
    if os.path.isdir(RESULTS_DIR):
        for entry in os.listdir(RESULTS_DIR):
            path = os.path.join(RESULTS_DIR, entry)
            if os.path.isdir(path):
                shutil.rmtree(path)
            else:
                os.remove(path)
    os.makedirs(SCREENSHOTS_DIR, exist_ok=True)




def _run_test(path):
    env = os.environ.copy()
    env["HEADLESS"] = "1"
    env["CHROME_HEADLESS"] = "1"
    env["SELENIUM_HEADLESS"] = "1"
    env["SCREENSHOT_DIR"] = SCREENSHOTS_DIR
    env["TEST_NAME"] = os.path.splitext(os.path.basename(path))[0]
    result = subprocess.run(
        ["python3", path],
        capture_output=True,
        text=True,
        env=env,
    )
    return result.returncode, result.stdout, result.stderr


def _write_results(rows):
    os.makedirs(RESULTS_DIR, exist_ok=True)
    out_path = os.path.join(RESULTS_DIR, "results.html")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("<html><head><meta charset='utf-8'>")
        f.write("<title>Test Results</title></head><body>")
        f.write("<h1>Test Results</h1>")
        f.write("<table border='1' cellpadding='6' cellspacing='0'>")
        f.write("<tr><th>Test</th><th>Status</th><th>Stdout</th><th>Stderr</th></tr>")
        for row in rows:
            f.write(
                "<tr>"
                f"<td>{html.escape(row['test'])}</td>"
                f"<td>{row['status']}</td>"
                f"<td><pre>{html.escape(row['stdout'])}</pre></td>"
                f"<td><pre>{html.escape(row['stderr'])}</pre></td>"
                "</tr>"
            )
        f.write("</table></body></html>")


def main():
    tests = _list_tests()
    if not tests:
        return

    rows = []
    for i, path in enumerate(tests):
        name = os.path.basename(path)
        answer = input(f"You want to execute the test {name} (Y/n)? ").strip().lower()
        if answer not in ("", "y"):
            break
        if i == 0:
            _clear_results()
        code, out, err = _run_test(path)
        rows.append(
            {
                "test": name,
                "status": "PASS" if code == 0 else "FAIL",
                "stdout": out,
                "stderr": err,
            }
        )

    if rows:
        _write_results(rows)


if __name__ == "__main__":
    main()
