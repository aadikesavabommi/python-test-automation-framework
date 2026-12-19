# Python Test Automation Framework

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![Pytest](https://img.shields.io/badge/Pytest-9.2.0-green?logo=pytest)
![Coverage](https://img.shields.io/badge/Local%20Coverage-100%25-brightgreen)
![Tests](https://img.shields.io/badge/Tests-83-brightgreen)
![GitHub Actions](https://github.com/aadikesavabommi/python-test-automation-framework/actions/workflows/python-tests.yml/badge.svg)

## Project Overview

A modular Python-based test automation framework designed to
perform functional, smoke, regression, and data-driven testing
using Pytest.

The framework demonstrates software testing best practices,
reusable test components, centralized fixtures, automated
reporting, execution logging, code coverage analysis, and
continuous integration using GitHub Actions.

## Key Features

- 83 automated test cases
- Functional, smoke, and regression testing
- Positive, negative, and boundary value testing
- JSON-based data-driven testing
- Parameterized test execution
- Centralized and reusable Pytest fixtures
- Reusable test data loader
- Exception handling and validation
- Automated execution logging
- Self-contained HTML test reports
- 100% local statement and branch coverage
- GitHub Actions CI/CD workflow
- Automated coverage quality gate
- Test report and log artifact uploads

## Technology Stack

| Technology | Purpose |
|------------|---------|
| Python | Application and automation development |
| Pytest | Test automation framework |
| Pytest-Cov | Code coverage integration |
| Coverage.py | Statement and branch coverage |
| Pytest-HTML | HTML test reporting |
| JSON | External test data management |
| Git | Version control |
| GitHub Actions | Continuous integration |
| Linux | CI execution environment |
| VS Code | Development environment |

## Project Structure

```text
python-test-automation-framework/
|
|-- .github/
|   |-- workflows/
|       |-- python-tests.yml
|
|-- src/
|   |-- __init__.py
|   |-- calculator.py
|   |-- validator.py
|
|-- tests/
|   |-- test_calculator.py
|   |-- test_validator.py
|
|-- test_data/
|   |-- calculator_data.json
|   |-- validator_data.json
|
|-- utils/
|   |-- __init__.py
|   |-- data_loader.py
|
|-- conftest.py
|-- pytest.ini
|-- requirements.txt
|-- .gitignore
|-- README.md
```

## Framework Architecture

```mermaid
flowchart TD
    A[JSON Test Data] --> B[Reusable Data Loader]
    B --> C[Parameterized Pytest Test Cases]
    D[Centralized Fixtures] --> C
    C --> E[Application Modules]
    E --> F[Test Results]
    F --> G[HTML Reports]
    F --> H[Coverage Reports]
    F --> I[Execution Logs]
    J[GitHub Actions] --> C
```

## Application Modules

### Calculator Module

Automated validation of mathematical operations:

- Addition
- Subtraction
- Multiplication
- Division
- Power
- Modulo
- Division and modulo by zero exception handling

### Input Validator Module

Automated validation of user inputs:

- Email address validation
- Password validation
- Username validation
- Age validation
- Indian mobile number validation

## Test Execution Summary

| Test Module | Test Cases |
|-------------|-----------:|
| Calculator | 32 |
| Input Validator | 51 |
| Total | 83 |

| Test Suite | Test Cases |
|------------|-----------:|
| Smoke | 33 |
| Regression | 83 |
| Complete Suite | 83 |

Smoke tests are a subset of the regression suite.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/aadikesavabommi/python-test-automation-framework.git
cd python-test-automation-framework
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Linux/macOS:

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## Test Execution

### Execute all tests

```bash
python -m pytest -v
```

### Execute smoke tests

```bash
python -m pytest -m smoke -v
```

### Execute regression tests

```bash
python -m pytest -m regression -v
```

### Execute calculator tests

```bash
python -m pytest tests/test_calculator.py -v
```

### Execute input validator tests

```bash
python -m pytest tests/test_validator.py -v
```

## Code Coverage

Execute tests with statement and branch coverage:

```bash
python -m pytest -v --cov=src --cov-branch --cov-report=term-missing
```

Generate an HTML coverage report:

```bash
python -m pytest --cov=src --cov-branch --cov-report=html:reports/coverage
```

### Local Coverage Results

| Module | Statements | Branches | Coverage |
|--------|-----------:|---------:|---------:|
| Calculator | 17 | 4 | 100% |
| Input Validator | 35 | 22 | 100% |
| Total | 52 | 26 | 100% |

- Total tests executed: 83
- Passed: 83
- Failed: 0
- Missing statements: 0
- Partial branches: 0

## HTML Test Reports

Generate a self-contained HTML test report:

```bash
python -m pytest -v --html=reports/test_report.html --self-contained-html
```

Report location:

`reports/test_report.html`

Coverage report location:

`reports/coverage/index.html`

## Execution Logging

The framework automatically records test execution events
using Python's logging module and centralized Pytest fixtures.

Log file location:

`logs/test_execution.log`

Logging includes:

- Test execution start events
- Test execution completion events
- Test identifiers
- Timestamps
- Log severity levels

## Continuous Integration

The GitHub Actions workflow is configured to execute on:

- Pushes to the main branch
- Pull requests targeting the main branch
- Manual workflow execution

The pipeline performs:

1. Repository checkout
2. Python environment setup
3. Dependency installation
4. Smoke test execution
5. Regression test execution
6. Statement and branch coverage analysis
7. Coverage quality gate validation
8. HTML and XML report generation
9. Test artifact upload

The pipeline enforces a minimum coverage threshold of 100%.

Generated reports and logs are configured to be available
as downloadable GitHub Actions artifacts for 30 days.

## Testing Techniques

- Functional Testing
- Smoke Testing
- Regression Testing
- Data-Driven Testing
- Positive and Negative Testing
- Boundary Value Analysis
- Exception Testing
- Parameterized Testing
- Statement and Branch Coverage

## Skills Demonstrated

- Python Programming
- Object-Oriented Programming
- Software Test Automation
- Pytest Framework Development
- Modular Framework Design
- Test Data Management
- Test Case Design
- Debugging and Troubleshooting
- Automated Reporting
- CI/CD Integration
- Git and GitHub
- Linux

## Author

**Aadi Kesava Bommi**

Software Test Automation | SDET | Network Automation

- GitHub: https://github.com/aadikesavabommi