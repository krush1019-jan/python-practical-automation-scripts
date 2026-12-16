celsius = [0, 10, 20, 30, 40]

fahrenheit = []

for c in celsius:
    f = (c * 9/5) + 32
    fahrenheit.append(f)

print("Celsius:", celsius)
print("Fahrenheit:", fahrenheit)


users = [{"name": "AA", "age": 25}] 

names = [] 

for user in users: 
    names.append(user["name"]) 

print(names)


numbers = [25, 10, 45, 5, 60, 30]

maximum = numbers[0]

for num in numbers:
    if num > maximum:
        maximum = num

print("Maximum value:", maximum)


words = ["apple", "banana", "orange", "mango"]

result = []

for word in words:
    if len(word) == 1:
        result.append(word.upper())
    else:
        new_word = word[0].upper() + word[1:-1] + word[-1].upper()
        result.append(new_word)

print(result)


def check_prime(n):
    if n < 2:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False

    return True


def display_result(n):
    if check_prime(n):
        print(n, "is a prime number")
    else:
        print(n, "is not a prime number")


num = int(input("Enter a number: "))
display_result(num)