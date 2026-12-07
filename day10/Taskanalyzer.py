
print("========== Text Analyzer ==========")

user = input("Enter a sentence: ")

# 1. Count characters
print("\nTotal Characters:", len(user))

# 2. Count words
count_word = user.split()
print("Total Words:", len(count_word))

# 3. Count vowels and consonants
vowel_count = 0
consonant_count = 0

for char in user.lower():

    if char in "aeiou":
        vowel_count += 1

    elif char.isalpha():
        consonant_count += 1

# Display results
print("Total Vowels:", vowel_count)
print("Total Consonants:", consonant_count)

print("\n========== Analysis Complete ==========")
