#lab6-Q4
list1 = input("Enter first list of numbers (separated by space): ").split()
list2 = input("Enter second list of numbers (separated by space): ").split()

set1 = set(list1)
set2 = set(list2)

print("Union:", set1 | set2)
print("Intersection:", set1 & set2)
print("Difference (set1 - set2):", set1 - set2)