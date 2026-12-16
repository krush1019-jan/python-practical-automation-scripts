values = [25, 50, 120, 75, -5, 100, 40]
valid = []

for value in values:
    try:
        assert 0 <= value <= 100, "Invalid value"
        valid.append(value)

    except AssertionError:
        print("Warning: Value", value, "violates the boundary")

if len(valid) > 0:
    total = sum(map(lambda x: x, valid))
    average = total / len(valid)
    print("Valid values:", valid)
    print("Average:", average)
else:
    print("No valid values found")




try:
    numbers = list(map(lambda x: float(x), input("Enter two numbers: ").split()))

    a, b = numbers

    result = a / b

    print("Division =", result)

except ValueError:
    print("Error: Please enter valid numbers.")

except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")

except TypeError:
    print("Error: Invalid data type.")

except Exception as e:
    print("Error:", e)