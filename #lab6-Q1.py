#lab6-Q1
numbers = []
for i in range(5):
    num = float(input("Enter a number: "))
    numbers.append(num)

print("Sum:", sum(numbers))
print("Average:", sum(numbers) / len(numbers))
print("Maximum:", max(numbers))
print("Minimum:", min(numbers))