print("\n-- LIST --\n")
fruit_list = ["apple", "banana", "cherry"]
print(fruit_list)
print(fruit_list[0])
fruit_list.append("mango")
print(fruit_list)

print("\n-- SET --")
fruit_set = {"apple", "banana", "cherry"}
print(fruit_set)
fruit_set.add("mango")
print(fruit_set)

print("\n-- TUPLE --")
fruit_tuple = ("apple", "banana", "cherry")
print(fruit_tuple)
print(fruit_tuple[0])

print("\n-- DICTIONARY --")
fruit_prices = {"apple": 1, "banana": 1, "cherry": 2}
print(fruit_prices)
print(fruit_prices["apple"])
fruit_prices["apple"] = 3
print(fruit_prices)
