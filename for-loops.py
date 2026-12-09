# Using Range
for number in range(1, 5):
    print(number)

for _ in range(1,5):
    print("hello cohort 72")

for number in range(0,10,2):
    print(number) # by "twos" 0,2,4,6,8

print("loop is done")

# Looping through list
fruits = ["apple","banana","cherry"] # list

for fruit in fruits:
    print(fruit)

for index,fruit in enumerate(fruits):
    print(f"{index}{fruit}")

for index,fruit in enumerate(fruits):
    if fruits[index] == "banana":
      print(f"{index} {fruit}")

# List of Dictionaries
students = [
    {"name": "mike", "cohort": 72, "is_active": True},
    {"name": "steve", "cohort": 70, "is_active": True},
    {"name": "unc", "cohort": 74, "is_active": False}
]

# looping through the list of dictionary
for student in students:
    print(student)

for student in students:
    print(student["name"]) # name

# Create a function "show-students()" and use a for loop to iterate through list
# and print the name and "is_active"
def show_students():
    for student in students:
        print(f"{student["name"]}  {student["is_active"]}")

show_students() # now execute function


# Create a function show_is_active(), to show the students with the "is_active" status True
def show_is_active():
    for student in students:
        if student["is_active"] == False:
            print(f"{student["name"]} {student["cohort"]}")

show_is_active()