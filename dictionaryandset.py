#dictionary
info= {
  "name":"aruna",
  "cgpa":9.6,
  "marks":[98,97,95],
  "is_adult":True
}
print(info)

print(info["name"])

info["name"]=23 #immutable
print(info)

#null dictionary
nulldict={}
nulldict["name"]="apnacollege"
print(nulldict)

#nested dictonaries
student={
  "name":"rahul",
  "subjects":{
    "phy":97,
    "chem":98,
    "math":95
  }
}
print(student)
print(student["subjects"]["chem"])

#dictionary methods
print(student.keys())#nested wala chai print hudaina
print(list(student.keys()))#typecasting, 
print(list(student.values()))
print(student.items())

#print(student["name2"])#gives error
print(student.get("name2"))#gives none

student.update( {"age":23})
print(student)