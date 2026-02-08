# List Basics

# Create a list
colors = ["red", "green", "blue"]
print(colors)

# Mixed types
mixed = [42, "hello", 3.14, True]
print(mixed)

# Empty list
empty = []
print(empty)

print()

# Access by index
print(colors[0])
print(colors[-1])

print()

# Slice a list
nums = [10, 20, 30, 40, 50]
print(nums[1:4])
print(nums[:3])
print(nums[::2])

print()

# Check membership
print("red" in colors)
print("yellow" in colors)

print()

# Concatenation and repetition
a = [1, 2]
b = [3, 4]
print(a + b)
print(a * 3)
