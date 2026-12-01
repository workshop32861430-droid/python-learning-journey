#28 November 2026
#ADVANCED WORD FREQUENCY ANALYSER
import string
lines = []
print("Enter a paragraph:")
while True:
    line = input()
    if line == "":
        break
    lines.append(line)
paragraph = " ".join (lines)

paragraph = paragraph.lower()
for char in string.punctuation:
    paragraph = paragraph.replace(char, "")

words = paragraph.split()
unique_words = sorted(set(words))

total_words = len(words)

word_count = {}
for word in unique_words:
    word_count[word] = words.count(word)

print("\n============           WORD FREQUENCY ANLYSER           ============")
print(f"\nTotal Words : {total_words}")
print(f"Unique Words : {len(unique_words)}")

print("\nWord Freauencies:")
for key,value in word_count.items():
    print(f"{key:<15} : {value}")

if word_count:
    max_freq = max(word_count.values())
    print("\nMost Frequent Words:")
    for key,value in word_count.items():
        if value == max_freq:
            print(f"{key:<15} : {value}")

print("\nRepeated  Words:")
for key,value in word_count.items():
    if value > 1:
        print(f"{key:<15}")

print("\nPercentage Frequency:")
for key,value in word_count.items():
    percentage = (value / total_words)*100
    print(f"{key:<15} : {percentage:.2f}%")

print("\n============================================================")