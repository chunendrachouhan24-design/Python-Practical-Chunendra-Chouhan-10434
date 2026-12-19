# Name: Chunendra Chouhan | Roll No: RU-25-10434 | Unit: 2 | Question: 2.2
operations = 0

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def factorial(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    return 1 if n <= 1 else n * factorial(n - 1)

def recursive_sum(values):
    return 0 if not values else values[0] + recursive_sum(values[1:])

def binary_search(values, target, low=0, high=None):
    if high is None:
        high = len(values) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if values[mid] == target:
        return mid
    if target < values[mid]:
        return binary_search(values, target, low, mid - 1)
    return binary_search(values, target, mid + 1, high)

def count_operation(value=1, *, label="operation"):
    global operations
    operations += value
    print(label, "- total operations:", operations)

def transform(numbers):
    cleaned = list(filter(lambda x: x >= 0, numbers))
    evens = list(filter(lambda x: x % 2 == 0, cleaned))
    discounted = list(map(lambda x: round(x * 0.90, 2), evens))
    squared = list(map(lambda x: x ** 2, evens))
    return cleaned, evens, discounted, squared

while True:
    print("1.Fibonacci\n2.Factorial\n3.Recursive list sum")
    print("4.Binary search\n5.Function arguments/scope\n6.Data pipeline 0.Exit")
    choice = input("Enter choice: ").strip()
    try:
        if choice == "0":
            break
        elif choice == "1":
            n = int(input("How many Fibonacci terms? "))
            if not 0 <= n <= 30:
                print("Enter a value from 0 to 30.")
                continue
            print([fibonacci(i) for i in range(n)])
        elif choice == "2":
            print("Factorial:", factorial(int(input("Enter number: "))))
        elif choice == "3":
            values = list(map(int, input("Enter integers separated by spaces: ").split()))
            print("Recursive sum:", recursive_sum(values))
        elif choice == "4":
            values = sorted(map(int, input("Enter sorted/unsorted integers: ").split()))
            target = int(input("Target: "))
            print("Sorted list:", values)
            print("Index:", binary_search(values, target))
        elif choice == "5":
            count_operation(label="Default argument example")
            count_operation(2, label="Keyword argument example")
            print("Local variable example: local_value exists only inside its function.")
        elif choice == "6":
            values = list(map(float, input("Enter numbers separated by spaces: ").split()))
            cleaned, evens, discounted, squared = transform(values)
            print("Cleaned:", cleaned)
            print("Even values:", evens)
            print("10% discounted evens:", discounted)
            print("Squared evens:", squared)
        else:
            print("Invalid choice.")
            continue
        count_operation()
    except (ValueError, RecursionError) as error:
        print("Input/processing error:", error)
