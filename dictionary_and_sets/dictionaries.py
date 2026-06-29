# dictionaries
myself={
    "name":"mizba kowser",
    "age" : 18,
    "college ":"kec",
    "aim":"isro scientist"
}
print(myself)
# i can change value but not keys like name , values are mizba n stuff
# keys cannot be dict and list becuz theyre mutable
# values can be of any type

print(type(myself))

himself={
    "name":"nattala vikas",
    "age":23,
    "college":"nitb",
    "aim":"cgl officer"
}
print(himself)
# to access separate key values 
print(myself["name"])

# to change the value
myself["name"]="mizzy"
print(myself)
# to add new key value
myself["real name"]="mizba kowser"
print(myself)
