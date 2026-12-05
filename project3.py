sentence= input("enter a sentence: ")
char_count= len(sentence.replace(" ",""))
words = sentence.split()
word_count= len(words)
unique_words= set(words)
longest_word = ""
for word in words:
    if len(word) > len(longest_word):
        longest_word = word

print ("Charecter count (excluding spaces):", char_count)
print ("Word count:", word_count)
print ("Unique words:", unique_words) 
print ("Unique word count:", len(unique_words))
print ("Longest word:", longest_word)