string = "Today is Sunday and we don't need to wake up at 6 am"
words = string.split()
print("Number of words:", len(words))
for i, word in enumerate(words):
    print(f"Word {i + 1}: {word}")
    if word.isdigit():
        print(f"'{word}' is a number.")
        print(f"Position of '{word}': {i + 1}")
        