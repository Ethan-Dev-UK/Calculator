from batch_calculator import process_calculation

def test_process_calculation():
    assert process_calculation("add", "4", "6") == ("OK", 10, "")
def test_process_calculation2():
    assert process_calculation("divide", "4", "0") == ("ERROR", "", "DIVISION_BY_ZERO")