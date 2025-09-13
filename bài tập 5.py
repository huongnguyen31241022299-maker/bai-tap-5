# 1.Write a Python program to find the maximum and minimum values in a set.
s = {54, 98, 86, 87, 89553, 1, 4}
print(min(s))
# 2.Write a Python program to check if a given value is present in a set or not.
value = int(input("Enter a value: "))
if value in s:
    print(f"{value} is in {s}")
else:
    print(f"{value} is not in {s}")
# 3.Write a Python program to check if two given sets have no elements in common.
A = {'a', 'b', 'c'}
B = {'d', 'e', 'f', 'g', 'h'}
if A & B:
    print(f"have these elements in comment {A & B}")
else:
    print("no elements in common")
# 4.Write a Python program to find all the unique words and count the frequency of occurrence from a given list of strings. Use Python set data type.
# Program to find unique words and their frequency from a list of strings

sentences = [
    "python is great",
    "python is easy to learn",
    "sets are powerful in python"
]

words = []
for sentence in sentences:
    words.extend(sentence.split())

unique_words = set(words)

print("Unique words:", unique_words)

word_freq = {}
for word in unique_words:
    word_freq[word] = words.count(word)

print("\nWord Frequency:")
for word, freq in word_freq.items():
    print(f"{word}: {freq}")

# 5.Given two sets of numbers, write a Python program to find the missing numbers in the second set as compared to the first and vice versa. Use the Python set.
set_1 = {1, 2, 3, 4, 5, 6, 7}
set_2 = {5, 4, 3, 2, 1, 8, 9}
print(set_2 - set_1)
print(set_1 - set_2)