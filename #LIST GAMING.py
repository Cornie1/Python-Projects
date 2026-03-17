#LIST GAMING
listD=["BMW","Polo","Mercedes","Audi"]
print(listD)

listW=["BMW","Polo","Mercedes","Audi"]
print(len(listW))
#Different data types
listA=["BMW",3,True,"hello"]
print(type(listA))
#to tell the data types of the specified item in the list
print(type(listA[0]))
print(type(listA[1]))
print(type(listA[2]))
#list() constructs 
list2=list(("BMW","Polo","Audi"))
print(list2)
""" arrays list is ordered and changeable
Tuple is a collection which is ordered and unchangeable. Allows duplicate members.
Set is a collection which is unordered, unchangeable, and unindexed. No duplicate members.
Dictionary is a collection which is ordered and changeable. No duplicate members.
"""
print(listA[-1])
#Specifing a range of indexe
listW=["BMW","Polo","Mercedes","Audi","Volvo",]
print(listW[2:5])
#no start value it will start from the begining of the list 
listW=["BMW","Polo","Mercedes","Audi","Volvo",]
print(listW[:4])
#Removing the end value will do the opposite it will start from where specified and will go to the end of the list
listW=["BMW","Polo","Mercedes","Audi","Volvo",]
print(listW[1:])
#you can also do this with negatives
listW=["BMW","Polo","Mercedes","Audi","Volvo","toyota","Ferrari"]
print(listW[-4:-1])
#Checking  if an item exists
listW=["BMW","Polo","Mercedes","Audi","Volvo",]
if"Audi"in listW:
   print("Audi is in the list")
#changing values
listW=["BMW","Polo","Mercedes","Audi","Volvo","toyota","Ferrari"]
listW[2]="Ford"
print(listW)
#changing more values
listW=["BMW","Polo","Mercedes","Audi","toyota","Ferrari"]
listW[1:2]="Ford","volvo"
print(listW)
#inserting items into lists
listW=["BMW","Polo","Mercedes","Audi","Volvo","toyota","Ferrari"]
listW.insert(2, "Ferrari")
print(listW)

listW=["BMW","Polo","Mercedes","Audi","Volvo","toyota","Ferrari"]
listW.append("ford")
print(listW)

listW=["BMW","Polo","Mercedes","Audi","Volvo","toyota","Ferrari"]
luxury=["lambo","Rolls Royce","Ferrari"]
listW.extend(luxury)
print(listW)

listW=["BMW","Polo","Mercedes","Audi","Volvo","toyota","Ferrari"]
listW.remove("BMW")
print(listW)
#takes off the last one
listW=["BMW","Polo","Mercedes","Audi","Volvo","toyota","Ferrari"]
listW.pop()
print(listW)
#SHORTCUT
listW=["BMW","Polo","Mercedes","Audi","Volvo","toyota","Ferrari"]
del listW[0]
print(listW)
#clears all content from the list
listW=["BMW","Polo","Mercedes","Audi","Volvo","toyota","Ferrari"]
listW.clear()
print(listW)
#loop through a list
listW=["BMW","Polo","Mercedes","Audi","Volvo","toyota","Ferrari"]
for x in listW:
    print(listW)

listW=["BMW","Polo","Audi"]
for i in range(len(listW)):
    print(listW[i])

#using a while loop
listW=["BMW","Polo","Audi"]
i=0
while i<len(listW):
    print(listW[i])
    i=i+1

listW=["BMW","Polo","Audi"]
[print(x) for x in listW]

cars =["bmw","Polo","Audi","Mercedes"]
list=[]

for x in cars:
    if "M" in x:
        list.append(x)
print(list)

cars=["bmw","Polo","Audi","Mercedes"]
list= [x for x in cars if "M" in x]
print(list)

list=["bmw","Polo","Audi","Mercedes"]
list = [x for x in range(10)]
print(list)
list= [x for x in range(10) if x<5]
print(list)

cars=["bmw","Polo","Audi","Mercedes"]
list=[x.upper() for x in cars]
newlist=['Ford' for x in cars]
print(list)
print(newlist)
list=[x if x != "Polo" else "Ford" for x in cars]
print(list)

list=["bmw","Polo","Audi","Mercedes"]
list.sort()
print(list)

list=[100,50,25,10,124,46,12]
list.sort(reverse=True)
print(list)

list=["bmw","Polo","Audi","Mercedes"]
def myfunc(n):
    return abs(n-50)
list=[100,50,65,82,32]
list.sort(key= myfunc)
print(list)

list=["bmw","Polo","Audi","Mercedes"]
list.sort(key=str.lower)
print(list)
#just use mylist=list its not that hard :P
cars=["bmw","Polo","Audi","Mercedes"]
mylist=cars.copy()
print(mylist)
#joining lists together
hh=["bmw","Polo","Audi","Mercedes"]
dd=[1,3,4]

list3=hh+dd
print(list3)
#joining lists together using append and a for 
hh=["bmw","Polo","Audi","Mercedes"]
dd=[1,3,4]
for x in dd:
    hh.append(x)
print(hh)

hh=["bmw","Polo","Audi","Mercedes"]
dd=[1,3,4]

hh.extend(dd)
print(hh)

"""Append() adds an element at the end of the list
Clear() removes all the elements from the list
copy() returns a copy of the list
count() returns the number of elements with the specified value
extend() add the elemendts of a list
index() returns the index of the first element with the specified value
insert()
pop()
remove()
sort()"""




