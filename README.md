# Calculator

A Python 3 calculator used from the Terminal, built step by step in SCCM4910.

## What it will do
Add, subtract, multiply and divide two numbers; display the result.

## How to run it
Run: ./run.sh
Enter the first number, operator (+ - * /), then second number.
The program prints Result: followed by the answer.

# Coursework

## What it will do
The application uses Python to perform arithmetic operations and handles invalid inputs without stopping the processing of subsequent calculations.

## Acceptance Criteria
 - Supports addition, subtraction, multiplication and division.
 - Accepts positive, negative and decimal numbers.
 - Ignore whitespace
 - Handle invalid operations and division by zero
 - Process multiple calculations from a CSV file
 - Pass all automated tests
 - Run successfully inside a Docker container
 - Automatically build and test the Docker image through GitHub Actions
 
## Software Requirements
 - Python 3.11
 - Git
 - Docker
 - Pytest
 
## Included Features
 - R1
 - R2
 - R3
 - R4
 - R5
 - R8
 - R9
 - R10
 
## Commands

### Running Calculator from CSV files
 - python3 batch_runner.py data/normal.csv results.csv
 - python3 batch_runner.py data/mixed.csv mixed-results.csv

### Automated Testing
 - python3 -m pytest -v
 - ./check.sh

### Git Pre-Commit Hook
 - cp hooks/pre-commit .git/hooks/pre-commit
 - chmod +x .git/hooks/pre-commit
 
### Docker
 - 
 
## Reused Materials
calculator.py, supplied batch_runner.py, batch_calculator.py, CSV files. 

## AI Declaration
AI was used to further explain coursework requirements and what each stage was asking me to do. 
AI was also used to help run the Dockerfile using Podman