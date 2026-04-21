#lists in python
#can store anything in lists be it int,string, lists itself


my_lists = [1,2,"harsh",[1,2,"Nikki"],2.0]
print(my_lists[3][2]) #Nikki

#slicing in lists
print(my_lists[1:3]) #[2, 'harsh']
print(my_lists[-3:4]) #['harsh', [1, 2, 'Nikki']]
print(my_lists[-3:]) #['harsh', [1, 2, 'Nikki'], 2.0]
print(my_lists[:]) #[1,2,"harsh",[1,2,"Nikki"],2.0] whole list

print(my_lists[::2]) # here that last value is the itteration i.e 2 in this case so it will select alternative values from the list [1, 'harsh', 2.0] by default its 1
print(my_lists[1::2]) #[2, [1, 2, 'Nikki']]

#APPEND
#Using this in lists will add the value in the last of the list
#lists are mutable
#That means we can add and change the values in the list

my_lists.append("new_val")
print(my_lists) #[1, 2, 'harsh', [1, 2, 'Nikki'], 2.0, 'new_val']

#If you want to add a value in list at any index 
#we use insert 

my_lists.insert(2,'three')
print(my_lists) #[1, 2, 'three', 'harsh', [1, 2, 'Nikki'], 2.0, 'new_val']

#for deleting values from the list
#we use pop
#its deletes the last value

my_lists.pop()
print(my_lists) #[1, 2, 'three', 'harsh', [1, 2, 'Nikki'], 2.0]

#reverse in lists
new_list=[1,2,3]

#permanent rev
new_list.reverse()
print(new_list)

#temp rev, need to rev for logical purposes
for i in reversed(new_list):
    print(i)
print(new_list)

print(new_list[::-1])

#You can also peform sqaure, add loop with condition inside list
we_list=[1,2,3,4,5,6]
we_list_new=[i*i for i in we_list if(i%2)==0] #Loop through we_list, keep only even numbers (if i%2==0), and square each one (i*i).
print(we_list_new)

we_list[1]=100,200,300
print(we_list)
print(we_list[1][2])

#Dictionary 

#Behaves same as lists
#They are also mutable
#Each key is assigned or linked with a value

dict = {'x':1,'y':2,'z':3}
print(dict)
print(dict['x']) #1

dict.pop("z") # deleting item from dictionary is not same like list, it requires an argument and that is suppose to be a key
print(dict)

print(dict.items())

dict1 = {'x':1,'y':2,'z':3,'a':'harsh','demo':{'x':2,'y':2}}
print(dict1['demo']['y']) #2


#sets

#automatically removes duplicates
#used to peform operations like union....

a = {1,2,3,4,5,5,5,6,6,7,7}
print(a) #{1, 2, 3, 4, 5, 6, 7} all the duplicates are removed automatically

a.add(8)
print(a) #{1, 2, 3, 4, 5, 6, 7, 8}
a.remove(1)
print(a) #{2, 3, 4, 5, 6, 7, 8}

# sets operations
a={1,2,3}
b={2,3,4,5}
print(a.union(b)) #{1, 2, 3, 4, 5}
print(a.intersection(b)) #{2, 3}

a = {} # empty set cant be created simple curly braces, this is actually a dictionary
print(type(a)) #<class 'dict'>

a = set()
print(type(a)) #<class 'set'>



#tuples (not much useful in DE, we generally convert a tuple into a list)
tup = (1,2,3,4,5,5)
print(tup)

#convert this tup to list 
newList = list(tup)
newList.append(6)
print(newList)





