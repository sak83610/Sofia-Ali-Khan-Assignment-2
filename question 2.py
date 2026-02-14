"""
Question 2: Word Count from File

This program:
1. Reads text from input.txt
2. Splits text into words
3. Counts each word
4. Prints the result and saves it in output.txt
"""

# empty dictionary to store word counts
word_dict = {}

# Read  input.txt
with open("input.txt", "r") as file:
    text = file.read()

# Split into words
words = text.split()

# Count each word
for word in words:
    word_dict[word] = word_dict.get(word, 0) + 1
    # .get(word, 0) returns current count or 0 if word is not present
    # if present, the count is increased by 1 and stored back in the dictionary  

# Write the result to output.txt
with open("output.txt", "w") as out_file:
    print("Word_Count:")
    out_file.write("Word_Count:\n")

    for word, count in word_dict.items():
        line = f"{word}: {count}" #formatted string
        print(line)
        out_file.write(line + "\n")
