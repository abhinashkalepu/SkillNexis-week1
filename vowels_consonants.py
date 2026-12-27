text = input("Enter a string: ")
vowels_set = "aeiouAEIOU"
vowels = 0
consonants = 0

for ch in text:
    if ch.isalpha():
        if ch in vowels_set:
            vowels += 1
        else:
            consonants += 1

print(f"Vowels: {vowels}")
print(f"Consonants: {consonants}")