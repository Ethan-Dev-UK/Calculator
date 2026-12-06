"""Complete this function for the SCCM4910 coursework.

Place this file beside your existing lab calculator.py. The runner and
file handling are supplied; write your own processing logic and tests.
"""

from calculator import add, subtract, multiply, divide, powers

def process_calculation(operation, a_text, b_text):

    """Return (status, result, error_code) for one calculation.

    Inputs are strings. Trim whitespace and use the four imported lab functions.
    Success: ("OK", numeric_result, "").
    The error_code is empty on success because there is no error to report.
    Error: ("ERROR", "", error_code).

    Check errors in order: UNKNOWN_OPERATION, INVALID_NUMBER, DIVISION_BY_ZERO.
    See the brief for the full contract. You may add small helper functions.
    """

    # Check the operation
    valid_operations = ["add", "subtract", "multiply", "divide", "power"]

    if operation not in valid_operations:
        return ("Error", "", "UNKNOWN_OPERATION")

    # Remove whitespace and validate numbers
    a_text = a_text.strip()
    b_text = b_text.strip()

    # Check for division by zero
    try:
        a = float(a_text)
        b = float(b_text)

    except ValueError:
        return ("ERROR", "", "INVALID_NUMBER")

    # Check if divising by 0
    if (operation == "divide" and b == 0):
        return ("ERROR", "", "DIVISION_BY_ZERO")

    # Perform the calculation and return the result
    if(operation == "add"):
        result = add(a,b)
    if(operation == "subtract"):
        result = subtract(a,b)
    if(operation == "multiply"):
        result = multiply(a,b)
    if(operation == "divide"):
        result = divide(a,b)
    if(operation == "power"):
        result = powers(a,b)

    return ("OK", result, "")

    # raise NotImplementedError("Complete process_calculation for the coursework")
