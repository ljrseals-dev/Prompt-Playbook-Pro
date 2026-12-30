# Unsloth documentation acceptance

Dependency-free checks for qualification records. Run from the repository root:

    python -m unittest discover -s tests/unsloth -p "test_*.py" -v

These checks inspect documentation and contract fixtures only. They do not contact Studio, import Unsloth, inspect credentials, install packages, or execute model code. Passing documentation checks is not runtime, API, security, model, or hardware acceptance.
