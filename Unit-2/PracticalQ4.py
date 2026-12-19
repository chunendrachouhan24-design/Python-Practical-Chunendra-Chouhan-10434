# Name: Chunendra Chouhan | Roll No: RU-25-10434 | Unit: 2 | Question: 2.3
import math

class NegativeSqrtError(Exception):
    pass

history = []

def calculate(operation, value, second=None):
    if operation == "add":
        return value + second
    if operation == "subtract":
        return value - second
    if operation == "multiply":
        return value * second
    if operation == "divide":
        return value / second
    if operation == "power":
        return value ** second
    if operation == "sqrt":
        if value < 0:
            raise NegativeSqrtError("Cannot calculate square root of a negative number.")
        return math.sqrt(value)
    if operation == "log":
        return math.log(value)
    if operation == "sin":
        return math.sin(math.radians(value))
    if operation == "cos":
        return math.cos(math.radians(value))
    if operation == "tan":
        return math.tan(math.radians(value))
    raise ValueError("Unknown operation.")

while True:
    print("Operations: add subtract multiply divide power sqrt log sin cos tan")
    print("Type exit to stop.")
    operation = input("Operation: ").strip().lower()
    if operation == "exit":
        break
    try:
        a = float(input("First value: "))
        b = None
        if operation in {"add", "subtract", "multiply", "divide", "power"}:
            b = float(input("Second value: "))
        result = calculate(operation, a, b)
    except ZeroDivisionError:
        print("Error: division by zero is not allowed.")
    except NegativeSqrtError as error:
        print("Custom error:", error)
    except ValueError as error:
        print("Value error:", error)
    except OverflowError:
        print("Error: result is too large.")
    else:
        print("Result:", result)
        history.append((operation, a, b, result))
    finally:
        print("Audit: calculation attempt completed.")

print("Valid calculation history:")
for record in history:
    print(record)
