#t1:
text ='Hello'
result = list(text)
print(result)

#t2:
sen = "python is easy to learn"
words = sen.split()
print(words)

#T3:
words = ["I", "love", "Python"]

result = " ".join(words)
print(result)

#t4:

word = "education"
vowels = ['a', 'e', 'i', 'o', 'u']

count = sum(map(word.count, vowels))
print(count)

#t5:
text = "python is easy and python is powerful"

words = text.split()
count = words.count("python")

print(count)

#t6:
names = ["jyoti", "rahul", "sneha"]
names = list(map(str.title, names))
print(names)

#t7:
items = ["data", "science", "is", "fun"]

items[1] = "analytics"

result = " ".join(items)
print(result)

#t8:
languages = ["I", "love", "Java"]

languages[2] = "Python"

result = " ".join(languages)
print(result)

#t9:

cities = ["Delhi", "Mumbai", "Chennai", "Kolkata"]

result = ", ".join(cities)
print(result)

#t10:
text = "Python"

letters = list(text)
letters.reverse()

result = "".join(letters)
print(result) 



