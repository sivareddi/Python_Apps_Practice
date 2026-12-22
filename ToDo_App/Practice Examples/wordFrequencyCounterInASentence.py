input_sentence = input("Please enter a sentence: ")
words = input_sentence.split()
dict_words_count = {}
for word in words:
    dict_words_count[word] = dict_words_count.get(word, 0) + 1

for key, value in dict_words_count.items():
    print(f"{key} : {value}")


#words = ['python', 'is', 'easy', 'and', 'python', 'is', 'powerful']