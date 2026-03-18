#Task:1 loop control statement
for i in range(1,10):
    if i == 5:
        break
    print(i)

#2.continue

for i in range(1,10):
    if i == 3:
        continue
    print(i)


#print num 1 to 10m using forloop

for i in range(1,10):
    print(i)


#task:1 print  even numbers between 1 to 10


for i in range(1,11):
    if i % 2 == 0:
        print(i)

for i in range(2,11,2):
    print(i)


#print each character of the string

text = "Education"
for char in text:
    print(char)

# print al items  in the list

data = {"joney", "rosie", "marie"}
for items in data:
    print(items)

#find the sum of number 1 to 10

total = 0
for i in range(1,11):
    total += i
print("total")

#Task 7:print multiplication table of 5
num = 5
for i in range(1,11):
    print(num, "x", i , "=", num*i)

#count how many vowels in string

text = "Hello World"
vowels = "aeiouAEIOU"
count = 0

for ch in text:
    if ch in vowels:
        count += 1
print(count)

#Task 9 : print num in reverse order from 1 to 10

for i in range(10,1,-1):
    print(i)


#Task 10 :print square of 1 to 5

for i in range(1,6):
    square = i ** 2
    print(square)

for i in range(1,6):
    print(i ** 2)