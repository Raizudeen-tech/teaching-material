name = "Alice"
age = 20

print("Name: " + name)
print("Age: " + str(age))  # Convert int to string

# Output:
# Name: Alice
# Age: 20
# Note: + only works with strings. If you try "Age: " + age, you'll get a TypeError.


name = "Alice"
age = 25
message = "My name is {} and I am {} years old.".format(name, age)
print(message)

price = 1234.5678
print(f"{price:.2f}")      # 1234.57

name = "Alice"
age = 25
print(f"{name=}, {age=}")
print("Name:", name, ", Age:", age)

# List
lst = list(map(int, input("Enter list values: ").split()))

# Tuple
tup = tuple(map(int, input("Enter tuple values: ").split()))

# Set
st = set(map(int, input("Enter set values: ").split()))

# Dictionary
n = int(input("How many dictionary items? "))
d = {}
for _ in range(n):
    key = input("Enter key: ")
    value = input("Enter value: ")
    d[key] = value

print("List:", lst)
print("Tuple:", tup)
print("Set:", st)
print("Dictionary:", d)


n = int(input("Enter a number: "))
count = 0

if n > 1:
    for i in range(1, n + 1):
        if n % i == 0:
            count += 1

    if count == 2:
        print("Prime")
    else:
        print("Not Prime")
else:
    print("Not Prime")

n = int(input("Enter a number: "))
count = 0
i = 1

while i <= n:
    if n % i == 0:
        count += 1
    i += 1

if count == 2:
    print("Prime")
else:
    print("Not Prime")