#list
marks=[10,20,32.3,2.2,44,5]
print(marks)
print(type(marks))
print(marks[0])
print(marks[1])

#Indexing
student=("aruna",21,500)
print(student[0])
print(student[1])

#list are mutable,string are immutable
# student=("aruna",21,500)
# student[0]="ram"
# print(student)  #this is string so we cant assign values to index

#but in case of list
s=["ram",20,30]
s[0]="aru"
print(s)

#list slicing is same like string slicing

#list methods
list=[2,1,3]
print(list.append(4))#lastma 4 add hunxa
print(list)
print(list.sort())#ascending order
print(list)
print(list.sort(reverse=True))#descending order
print(list)

list=['d','h','k']
print(list.reverse())
print(list)
print(list.insert(0,'a'))
print(list)
print(list.remove('d'))
print(list)
print(list.pop(0))
print(list)

#tuples
tup=(1,2,3,)
print(type(tup))

#function in tuples
a=(1,2,3)
a=tup.index(3)
print(a)

#WAP to ask user to enter names of 3 favourite movies and store them in a list
# mov1=input("Enter 1st movie")
# mov2=input("Enter 2nd movie")
# mov3=input("Enter 3rd movie")
# movies=[]
# movies.append(mov1)
# movies.append(mov2)
# movies.append(mov3)
# print(movies)

#WAP to check if a list contains palindrome or not
list=['a','n','d']
a=list[0:3]
print(a)
b=list[::-1]
print(b)

if a==b:
  print("palindrome")
else:
  print("not palindrome")

#with reverse function
list1=[1,2,1]
copy=list1.copy()#coppy the list so the list wont change
copy.reverse()
if(copy==list1):
  print("is palindrome")
else:
  print("not palindrome")


