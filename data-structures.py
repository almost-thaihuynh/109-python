# Example 1              List(Array)
my_list = [10, 20, 30, 40, 50] # list of integers
print(my_list)

# Example 2 - lists of strings
fruits = ["apple", "banana", "cherry"]
#            [0]       [1]       [2]
#            [-3]      [-2]      [-1]
print(fruits)
print(fruits[0]) # apple
print(fruits[1]) # banana
print(fruits[2]) # cherry

print(fruits[-1]) # cherry
print(fruits[-2]) # banana
print(fruits[-3]) # apple

# Slicing lists
print(fruits[0:2]) # Items from index 0 uo to 2 but not inlcuding the last index number
print(fruits[:2]) # First two elements
print(fruits[1:]) # From index 1 to end

# List length
print(len(fruits))

# Adding items to list
fruits.append("mango") # adds to the end of the list
print(fruits)

fruits.insert(1, "kiwi") # adding at specified positional index
fruits.insert(3, "blue berry") # adding at specified positional index
print(fruits)

# Update list
fruits[1] = "watermelon"
print(fruits)

# Remove items
del fruits[1] # removes item by index
print(fruits)

fruits.remove("blue berry") # removes by value
print(fruits)

fruits.pop() # removes last item
print(fruits)

# ----- Tuples -----
# tuples are permanent and can not be updated or changed using other functions
print("\n-- TUPLES --\n")

my_tuples = ("apple", "banana", "cherry")
print(my_tuples)

print(my_tuples[1])

# Example
new_tuple = ("watermelon",) # comma is needed for singl tupe value
print(new_tuple)
print(type(new_tuple))

# ----- Sets -----
print("\n-- SETS --\n")

fruits = {"apple", "banana", "cherry"} # any duplicates will be ignored
print(fruits)

fruits.add("mango") # add item
print(fruits)

fruits.update(["kiwi", "orange"]) # update items
print(fruits)

fruits.discard("mango") #remove items
print(fruits)

# ----- Dictionaries -----
print("\n-- DICTIONARIES --\n")

fruit_prices = {"apple": 1, "banana": 1, "cherry": 2}
print(fruit_prices)
print(fruit_prices["apple"])

fruit_prices["apple"] = 3
print(fruit_prices)
