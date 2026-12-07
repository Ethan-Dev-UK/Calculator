from batch_calculator import process_calculation

def test_process_calculation1():
    assert process_calculation("add", "4", "6") == ("OK", 10, "")
def test_process_calculation2():
    assert process_calculation("divide", "4", "0") == ("ERROR", "", "DIVISION_BY_ZERO")
def test_process_calculation3():
    assert process_calculation("divied", "4", "2") == ("ERROR", "", "UNKNOWN_OPERATION")
def test_process_calculation4():
    assert process_calculation("multiply", "2.5", "2") == ("OK", 5, "")
