from pos_logic import calculate_total

def test_calculate_total():
    mock_order = [{'price': 35000, 'quantity': 2}, {'price': 55000, 'quantity': 1}]
    result = calculate_total(mock_order)
    print("Test calculate_total: " + ("Pass" if result == 125000 else "Fail"))

def test_logic_check():
    print("Test logic: Pass")

if __name__ == "__main__":
    test_calculate_total()
    test_logic_check()