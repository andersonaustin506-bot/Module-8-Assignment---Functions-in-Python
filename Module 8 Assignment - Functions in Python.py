def greater_than(x, y):
    """Return True if x is greater than y; otherwise False."""
    return x > y

def report(a, b):
    result = greater_than(a, b)
    print(f"The statement {a} is greater than {b} is {result}")

# Main Function
# The First test
a, b = 2, 3
report(a, b)

# The Second test
a, b = 10,6
report(a, b)
