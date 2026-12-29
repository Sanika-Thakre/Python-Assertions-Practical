"""
Python Practical: Understanding the assert Keyword
Tasks:
1. Check that a number is neither None nor 0 before other checks.
2. Assert that a string contains only alphanumeric characters.
3. Assert that a dictionary contains a required key-value pair.
4. Assert that all dictionaries in a list have consistent key names.
"""


def check_positive_number(number):
    """Check that number is not None, not zero, and is positive."""
    # Task 1: These assertions must happen before the positivity check.
    assert number is not None, "Number must not be None."
    assert number != 0, "Number must not be zero."

    assert number > 0, "Number must be positive."
    return True


def check_alphanumeric(text):
    """Check that a string contains only letters and numbers."""
    # Task 2
    assert isinstance(text, str), "Input must be a string."
    assert text.isalnum(), "String must contain only alphanumeric characters."
    return True


def check_key_value(data, key, expected_value):
    """Check that a dictionary contains the required key-value pair."""
    # Task 3
    assert isinstance(data, dict), "Input must be a dictionary."
    assert key in data and data[key] == expected_value, (
        f"Dictionary must contain {key!r}: {expected_value!r}."
    )
    return True


def check_consistent_keys(records):
    """Check that every dictionary has the same set of keys."""
    # Task 4
    assert isinstance(records, list), "Input must be a list."
    assert len(records) > 0, "List must not be empty."
    assert all(isinstance(item, dict) for item in records), (
        "Every item in the list must be a dictionary."
    )

    expected_keys = set(records[0].keys())
    assert all(set(item.keys()) == expected_keys for item in records), (
        "All dictionaries must have the same key names."
    )
    return True


if __name__ == "__main__":
    print("PYTHON ASSERTION PRACTICAL")
    print("-" * 30)

    # Task 1 demonstration
    print("\nTask 1: Positive number")
    print("Valid input (5):", check_positive_number(5))

    # Task 2 demonstration
    print("\nTask 2: Alphanumeric string")
    print("Valid input ('Python123'):", check_alphanumeric("Python123"))

    # Task 3 demonstration
    print("\nTask 3: Required dictionary key-value pair")
    student = {"name": "Asha", "roll_no": 12, "branch": "CSE"}
    print("Valid input:", check_key_value(student, "roll_no", 12))

    # Task 4 demonstration
    print("\nTask 4: Consistent dictionary keys")
    students = [
        {"name": "Asha", "roll_no": 12},
        {"name": "Ravi", "roll_no": 13},
        {"name": "Neha", "roll_no": 14},
    ]
    print("Valid input:", check_consistent_keys(students))

    # Invalid examples: errors are caught so the whole program can continue.
    print("\nInvalid input demonstrations")
    examples = [
        ("Task 1", lambda: check_positive_number(0)),
        ("Task 2", lambda: check_alphanumeric("Python 123")),
        ("Task 3", lambda: check_key_value(student, "roll_no", 99)),
        ("Task 4", lambda: check_consistent_keys([
            {"name": "Asha", "roll_no": 12},
            {"name": "Ravi", "age": 13},
        ])),
    ]

    for task_name, operation in examples:
        try:
            operation()
        except AssertionError as error:
            print(f"{task_name} caught AssertionError: {error}")

    print("\nProgram completed.")
