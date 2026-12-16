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


strings = ["madam", "hello", "level", "python", "radar"]

while True:
    print("\n----- MENU -----")
    print("1. Display palindrome strings")
    print("2. Find longest and shortest string")
    print("3. Convert every 2nd character to uppercase")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    # 1. Palindrome strings
    if choice == 1:
        print("Palindrome strings:")

        for s in strings:
            if s == s[::-1]:
                print(s)

    # 2. Longest and shortest string
    elif choice == 2:
        longest = max(strings, key=len)
        shortest = min(strings, key=len)

        print("Longest string:", longest)
        print("Length of longest string:", len(longest))

        print("Shortest string:", shortest)
        print("Length of shortest string:", len(shortest))

    # 3. Every 2nd character uppercase
    elif choice == 3:
        result = []

        for s in strings:
            new_string = ""

            for i in range(len(s)):
                if (i + 1) % 2 == 0:
                    new_string += s[i].upper()
                else:
                    new_string += s[i]

            result.append(new_string)

        print("Modified strings:", result)

    # 4. Exit
    elif choice == 4:
        print("Program ended.")
        break

    else:
        print("Invalid choice!")


def sort_tuples(tuples):
    return sorted(tuples, key=lambda x: x[-1])

my_list = [(2, 5), (1, 2), (4, 4), (2, 3), (2, 1)]

result = sort_tuples(my_list)

print("Original list:", my_list)
print("Sorted list:", result)


words = ['egg', 'is', 'best', 'for', 'geeks']
chars = ['g', 'o']

result = list(map(lambda word: "" if any(map(lambda ch: ch in word, chars)) else word, words))

result = list(map(lambda x: x, result))
result = list(map(lambda x: x, result))

print("Original list:", words)
print("Characters to remove:", chars)
print("Filtered strings:", list(map(lambda x: x, result)))



sentence = input("Enter a string: ")

words = sentence.split()

result = " ".join(map(lambda word: word[::-1], words))

print("New string:", result)



def all_alpha(string):
    frequency = {}

    # Count frequency of each letter
    list(map(lambda ch: frequency.update({ch: frequency.get(ch, 0) + 1})
             if ch.isalpha() else None, string))

    # Sort according to frequency
    result = sorted(frequency.items(), key=lambda x: x[1], reverse=True)

    return result


s = input("Enter a string: ")

print("Letters according to frequency:", all_alpha(s))



strings = ["Python", "C", "Java", "Programming", "AI"]

# Create pairs of (string, length) using map and lambda
temp = list(map(lambda x: (x, len(x)), strings))

# Sort according to length
temp.sort(key=lambda x: x[1])

# Get only strings using map
result = list(map(lambda x: x[0], temp))

print("Original list:", strings)
print("Sorted list:", result)