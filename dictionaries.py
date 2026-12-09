# Create
student = {
    "first_name": "Bruce",
    "last_name": "Wayne",
    "age": 28}


print(student["first_name"]) # Bruce
print(student["last_name"]) # Wayne
print(student["age"]) # 28
# print(student["major"]) # KEYERROR with called key(major)

print(student.get("first_name")) # Bruce
last_name_value = student.get("last_name")
print(last_name_value) # Wayne

print(student.get("major")) # if "major" is missing, return "undeclared"


# Adding new items (key:value)
student["graduation_year"] = 2027
print(student)
print(student["graduation_year"])

# XXXX
student["age"] = 44
print(student)
print(student["age"])

# Removing
student.pop("age") # Pop removed by key
print(student)

del student["last_name"]
print(student)

# Clear dictionary
student.clear()
print(student)

"""
  Mini-challenge

  1. Create a dictionary called 'song' with keys: 'title', 'artist', 'duration'.
  2. print the 'title' value.
  3. add a new key 'album'.
  4. update 'duration' to a new value.
  5. remove 'album'.
  6. print the dictionary length using len()
"""

song = {
    "title": "That one song",
    "artist": "That guy",
    "duration": 3
}
print(song)
print(song["title"])

song["album"] = "mini-challenge"
print(song)

song["duration"] = 4
print(song)

del song["album"]
print(song)

print(len(song))

print(song)