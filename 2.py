s = input("Enter a sentence: ")
frequency = {}

for ch in s.lower():
    if ch.isalpha():
        frequency[ch] = frequency.get(ch, 0) + 1

print("Alphabet frequency:", frequency)



s = input("Enter a sentence: ")
vowels = "aeiouAEIOU"
words = s.split()

result = max(
    words,
    key=lambda word: sum(
        1 for ch in word
        if ch.isalpha() and ch not in vowels
    )
)

print("Substring with maximum consonants:", result)



lst = list(map(int, input("Enter list elements: ").split()))

n = len(lst)

for i in range(n):
    rotated = list(map(lambda x: x, lst[i:] + lst[:i]))
    print(rotated)



data = {'a': 1, 'b': 2, 'c': 3}

result = dict(map(lambda item: (item[1], item[0]), data.items()))

print("Original dictionary:", data)
print("Inverted dictionary:", result)



numbers = [1, 2, 3, 2, 4, 1, 5, 3]
result = []

for num in numbers:
    if num not in result:
        result.append(num)

print("Original list:", numbers)
print("List after removing duplicates:", result)



def get_matrix_element(matrix, row, column):
    try:
        return matrix[row][column]

    except TypeError:
        return None

    except IndexError:
        return 0


matrix = [
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
]

print(get_matrix_element(matrix, 1, 1))
print(get_matrix_element(matrix, "1", 1))
print(get_matrix_element(matrix, 5, 1))