# nested dictionary

student={
    "name":"mizba kowser",
    "about_mizba":{
        "course":"cse(ai/ml)",
        "year":1
    }
}
print(student)
# can also just print about_mizba 
print(student["about_mizba"])
# to print specific thing from the nested dict
print(student["about_mizba"]["course"])