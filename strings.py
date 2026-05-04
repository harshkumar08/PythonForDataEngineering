# string act as an array in python
x = "harsh"
print(x[1]) #a

#slicing [0:n-1] 0th index is included and starts from here to n-1 which is not included
print(x[1:4]) #ars

#[:] - by default it will take [0:n] n is length of the string
print(len(x)) #5
print(x[:]) #harsh

#string functions
print(x.upper())

y = "my name is harsh"
my_list=y.split(" ") # this fn splits the string into list on the basis of space as delimiter
print(my_list)
print(y.count('a')) # counts the charater or the word you want to count



file = "raw_data.csv.parquet"
if(file.endswith(".csv")):
    print("It's a csv file")
else:
    print("Not a csv file")


str = "hello"
num = 10

print(num.isnumeric()) # this will return an error as the variable num is storing integer value, this fn isnumeric can only be used for strings

num1= "10"
print(num1.isnumeric()) # this will return true

numstr="1bcef10" # this is a string but has numbers as well, so if we want to check the string has number we can use isalnum()
print(numstr.isalnum()) 





