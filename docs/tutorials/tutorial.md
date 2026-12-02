# Tutorial

This tutorial shows how to install the project, run the analysis and execute the tests.

## 1. Create the development environment

    hatch env create

## 2. Run the program

    hatch run python -m sensor_report

## 3. Run the tests

    hatch run test

## 4. Run static analysis

    hatch run ruff check .

## 5. Generate the reference documentation

    mkdir -p docs/reference
    hatch run pdoc sensor_report -o docs/reference

## 6. Open the generated documentation

The generated documentation is available in:

    docs/reference/index.html
