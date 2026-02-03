def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    """"Multiply two numbers."""
    return a * b


def divide(a, b):
    """Divide two numbers with zero check."""
    if b == 0:
        return "Cannot divide by zero"
    return a / b