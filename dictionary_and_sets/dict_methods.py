student={
    "name":"mizba kowser",
    "about_her":{
        "age":18,
        "studies":"engineering",
        "course":"cse(ai/ml)"
    }
}

# 1. returning all keys
print(student.keys()) #it will not return nested keys
# conerting to list same as type casting
print(list(student))

# 2. returning all values 
print(student.values())

# 3. returns both keys, values like tupples
print(student.items())

# 4. returns the keys according to the value
print(student.get("name"))

# insert a specified item to dict 
(student.update({"city":"kuppam"}))
print(student)