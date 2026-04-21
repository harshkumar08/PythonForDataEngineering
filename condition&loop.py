# if elif

x = 9

if(x==10):
    print("Its a 10")
elif(x>=100):
   # print("Its a",x) # print(f"Its a {x}") can also be used to print the values using fsrting
    if((x>100)&(x<200)):
        print("Its between 100 & 200")
    else:
        print("Its not between 100 and 200")
else:
    print("smallest")


#loops

table_list = ["harsh", "nikki", "bhavya"]

for i in table_list:
    print(i)
    for x in i:
        print(x)

#break and continue 
table_list = ["harsh", "nikki", "bhavya"]
for i in table_list:
    if(i=="nikki"):
        break
    print(i)

for i in table_list:
    if(i=="nikki"):
        continue
    print(i)

#while loop
x = 1
while(x<10):
    print(x)
    x+=1
    