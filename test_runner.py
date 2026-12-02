import sys
import pytest


if __name__ == "__main__":
    args = [
        "tests",
        "--cov=iot_framework",
        "--cov-report=term-missing",
        "--cov-report=html:reports/coverage",
        "--cov-report=xml:reports/coverage.xml",
    ]
    sys.exit(pytest.main(args))
