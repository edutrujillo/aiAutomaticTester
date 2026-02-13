import os

from llm.generator import generate
from runner.executor import main as run_tests


if __name__ == "__main__":
    repo_root = os.path.dirname(os.path.abspath(__file__))
    os.chdir(repo_root)
    generate()
    run_tests()
