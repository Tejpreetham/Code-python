inp = input("Enter a word or sentence(without symbols,punctuation, and numbers):")
vowel = 0
consonent = 0
for x in inp:
    if x == "a" or x == "A" or x == "e" or x == "E" or x == "i" or x == "I" or x == "o" or x == "O" or x == "u" or x == "U":
            vowel += 1
    elif x != " ":
          consonent += 1          
print(f"there are {vowel} vowels and {consonent} consonents in {inp}")