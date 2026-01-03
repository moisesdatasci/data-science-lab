# Challenge 4: Filter words that begin with a vowel

words = ['perspicacious', 'sagacious', 'cerebration', 
         'epistemic', 'noetic', 'lucubration',
         'sapient', 'erudition', 'intellection'] 
vowels = 'aeiou'

result = []
for word in words:
    if word[0].lower() in vowels:
        result.append(word)

print(result)


# Explanation: We go through each word and if it starts with a vowel (uppercase or lowercase), we add it to the result list.