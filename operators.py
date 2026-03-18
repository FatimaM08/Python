#operators is general are used to perform operation on variables.
#Arithmatic
a = 20
b = 2
print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b)

#Relational
print(a < b)
print(a == b)

str1 = "jyoti"
str2 = "JYOTI"

print(str1 == str2)

#AND => condition => true => true
a = 4
b = 5
c = 6
print(b>a and c>b)

#OR => any condition is true , the output will be true.

print(b>a or a>c)

#true

#Assignment
a += 20 #== a = a + 20
b -= 2 # == b = b - 2
print(a)
#24

print(b)

#3

#input():need user side input
# => by default value always be in string

#num1 = input("enter your num1 value:")
#num2 = input("enter your num2 value:")

#print(int(num1) + int(num2))

#if else condition:
# => based on condition if we have multiples statements, then we can use if else condition

# =>Syntax:
#if Condition
   # true condition
#else:
    # true condition

#input with user name and password


username = "fatima"
password = 12345

if username == "fatima" and password == 1244:
    print("login sucessfully")
else:
    print("login unsucessfull")

#task 1:
# num = int(input("enter the num:"))
# if num > 0:
#     print("num is positive")
# elif num < 0:
#     print("num is negitive")
# else:
#     print("num is zero")


#even or odd

# num = int(input("enter the num:"))  
# if num %2 == 0:
#     print("num is even")
# else:
#     print("num is odd")    

#eligible for vote:

# age = int(input("enter the age:"))
# if age >= 18:
#     print("person is elligible")
# else:
#     print("person is  not elligible")     

#largest num among  three variables
# num1 = int(input("enter the num1:")) 
# num2 = int(input("enter the num2:")) 
# num3 = int(input("enter the num3:")) 

# if num1 > num2 and num1 > num3:
#     print(num1, "is greater")
# elif num2 >num1 and num2 > num3:
#     print(num2, "is greater")
# else:
#     print(num3,"is greater")

#num is divisible by 5:
# num = int(input("enter the num:")) 
# if num%5 == 0:
#     print(num, "is divisible by 5")
# else:
#     print(num, "is divisible not by 5")

#marks
# marks = int(input("enter the marks:")) 
# if marks >= 90 and marks >= 100:
#    print("Grade A+")
# elif marks >= 80 and marks < 90:
#     print("Grade A")
# elif marks >= 70 and marks < 80:
#     print("Grade B")
# else:
#     print("Grade C")

#check leap year or not
# year = int(input("enter the year:")) 

# if(year % 4 == 0  and year % 100 != 0) or (year % 400 == 0):
#     print("leep year")
# else:
#     print("not a leep year")

# num is divisable by 3 and 5:
# num = int(input("enter the number:"))
# if num %3 == 0 and num %5 == 0:
#     print( num,"is divisible by 3 and 5")
# else:
#     print( num,"is not divisible by 3 and 5")
