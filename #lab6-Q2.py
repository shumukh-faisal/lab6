#lab6-Q2
words_list = []
for i in range(5):
    w = input("Enter a word: ")
    words_list.append(w)
words_tuple = tuple(words_list)
print("First word:", words_tuple[0])
print("Last word:", words_tuple[-1])
print("Total words:", len(words_tuple))
search_word = input("Enter a word to search: ")
if search_word in words_tuple:
    print("Yes, it is in the tuple")
else:
    print("No, it is not in the tuple")