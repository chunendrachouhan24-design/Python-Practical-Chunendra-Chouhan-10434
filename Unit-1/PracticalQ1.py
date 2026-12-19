# Name: Chunendra Chouhan | Roll No: RU-25-10434 | Unit: 1 | Question: 1.1
def prime_check(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def prime_factors(n):
    factors, d = [], 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors

def is_armstrong(n):
    digits = str(abs(n))
    return sum(int(d) ** len(digits) for d in digits) == n

def is_palindrome(n):
    return str(n) == str(n)[::-1]

def gcd(a, b):
    while b:
        a, b = b, a % b
    return abs(a)

def pyramid(rows):
    for i in range(1, rows + 1):
        for j in range(1, i + 1):
            print(j, end=" ")
        print()

while True:
    print("1.Prime check and factors\n2.Armstrong and palindrome")
    print("3.GCD and LCM\n4.Numeric pyramid\n5.Future option\n0.Exit")
    try:
        choice = int(input("Enter choice: "))
    except ValueError:
        print("Please enter a valid integer.")
        continue

    if choice == 0:
        print("Program ended.")
        break
    elif choice == 1:
        try:
            n = int(input("Enter a positive integer: "))
            if n < 1:
                print("Number must be positive.")
                continue
            print("Prime:", prime_check(n))
            print("Prime factors:", prime_factors(n))
        except ValueError:
            print("Invalid number.")
            continue
    elif choice == 2:
        try:
            n = int(input("Enter an integer: "))
            print("Armstrong:", is_armstrong(n))
            print("Palindrome:", is_palindrome(n))
        except ValueError:
            print("Invalid number.")
            continue
    elif choice == 3:
        try:
            a = int(input("Enter first integer: "))
            b = int(input("Enter second integer: "))
            g = gcd(a, b)
            l = 0 if g == 0 else abs(a * b) // g
            print("GCD:", g, "LCM:", l)
        except ValueError:
            print("Invalid number.")
            continue
    elif choice == 4:
        try:
            rows = int(input("Enter number of rows (1-20): "))
            if not 1 <= rows <= 20:
                print("Rows must be between 1 and 20.")
                continue
            pyramid(rows)
        except ValueError:
            print("Invalid number.")
            continue
    elif choice == 5:
        pass  # Placeholder for a future option.
        print("This option will be added later.")
    else:
        print("Invalid choice. Try again.")
        continue
