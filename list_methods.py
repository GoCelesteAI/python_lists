# List Methods

# append and insert
fruits = ["apple", "banana"]
fruits.append("cherry")
print(fruits)

fruits.insert(1, "mango")
print(fruits)

print()

# remove and pop
fruits.remove("banana")
print(fruits)

last = fruits.pop()
print(f"Popped: {last}")
print(fruits)

print()

# sort and reverse
nums = [5, 2, 8, 1, 9]
nums.sort()
print(nums)

nums.reverse()
print(nums)

print()

# count and index
scores = [90, 85, 90, 70, 90]
print(f"Count of 90: {scores.count(90)}")
print(f"Index of 85: {scores.index(85)}")

print()

# Copy a list
original = [1, 2, 3]
copy = original.copy()
copy.append(4)
print(f"Original: {original}")
print(f"Copy: {copy}")
