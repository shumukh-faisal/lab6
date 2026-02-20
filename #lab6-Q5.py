#lab6-Q5
names = []
for i in range(5):
    name = input("Enter a name: ")
    names.append(name)

names_tuple = tuple(names)
print("Tuple of names:", names_tuple)

names_dict = {}
for name in names:
    names_dict[name] = len(name)
print("Dictionary (name: length):", names_dict)

unique_lengths = set(names_dict.values())
print("Set of unique name lengths:", unique_lengths)