THIS IS MY FIRST STEP TOWARDS TECH. I COMPLETED THE 100 DAYS CHALLENGE .AND AM VERY GLAD TO SHARE WHAT I LEARNED.
"""
PYTHON REVISION HANDBOOK
Based on the concepts and examples in app.py, main.py and snake.py.

How to use:
1. Read one section at a time.
2. Uncomment/run small examples when practising.
3. Change the values and predict the output.
4. Remember: methods are called with dot notation, e.g. word.upper().
"""

# ============================================================
# 1. BASIC BUILT-IN FUNCTIONS
# ============================================================

name = "jafar"
numbers = [10, 30,20, 40]

print(len(name))        # len(): number of characters/items
print(type(name))       # type(): tells the data type
print(max(numbers))     # max(): largest item
print(min(numbers))     # min(): smallest item
print(sum(numbers))     # sum(): adds numeric items
print(abs(-15))         # abs(): absolute value
print(round(3.56789, 2))# round(number, digits): rounds a number
print(sorted(numbers))  # sorted(): returns a new sorted list

# Conversion functions
print(int("25"))        # string -> integer
print(float("2.5"))     # string -> float
print(str(100))         # number -> string
print(list("abc"))      # string -> list of characters
print(tuple([1, 2]))    # list -> tuple
print(set([1, 1, 2]))   # removes duplicates
print(bool(1))          # converts to Boolean

# Useful built-ins
print(ord("A"))         # character -> Unicode number
print(chr(65))          # Unicode number -> character
print(range(1, 5))      # sequence of integers (commonly used in loops)
print(enumerate(["a", "b"], start=1))  # gives index and item
print(dir("hello"))     # lists available attributes/methods
# help(str)             # documentation about str and its methods


# ============================================================
# 2. STRING METHODS AND STRING OPERATIONS
# Strings are immutable: methods return a new string.
# ============================================================

word = "  Hello Python  "

print(word.upper())       # upper(): uppercase
print(word.lower())       # lower(): lowercase
print(word.title())       # title(): capitalise each word
print(word.capitalize())  # capitalize(): capitalise first character
print(word.strip())       # strip(): remove spaces at both ends
print(word.lstrip())      # lstrip(): remove left-side spaces
print(word.rstrip())      # rstrip(): remove right-side spaces
print(word.replace("Python", "World"))  # replace(old, new)
print(word.find("Python"))  # find(): index; returns -1 if absent
print(word.count("o"))      # count(): number of occurrences
print(word.startswith("  He"))  # startswith(): True/False
print(word.endswith("  "))      # endswith(): True/False
print("123".isdigit())     # isdigit(): only digit characters?
print("abc".isalpha())     # isalpha(): only letters?
print("abc123".isalnum())  # isalnum(): letters/numbers only?
print("hello".islower())   # islower(): lowercase?
print("HELLO".isupper())   # isupper(): uppercase?

# Indexing and slicing
text = "Jafar"
print(text[0])       # first character
print(text[-1])      # last character
print(text[1:4])     # index 1 up to (not including) 4
print(text[:3])      # beginning to index 2
print(text[2:])      # index 2 to end
print(text[::-1])    # reverse a string
print(text[::2])     # every second character

# Concatenation, repetition and f-strings
first = "Jafar"
last = "Haque"
print(first + " " + last)  # concatenate strings
print("Hi " * 3)           # repeat string
print(f"My name is {first} and I am {19} years old.")
print("My name is {}.".format(first))

# split(): string -> list
sentence = "Python is fun"
words = sentence.split()          # split on whitespace
csv_words = "red,blue,green".split(",")
print(words, csv_words)

# join(): iterable of strings -> one string
print(" ".join(words))
print("-".join(["2026", "12", "20"]))

# Common string tasks
s = "level"
print(s == s[::-1])               # palindrome check
print(sum(1 for ch in "Hello" if ch.lower() in "aeiou"))  # vowel count


# ============================================================
# 3. LIST METHODS
# Lists are ordered and mutable (you can change them).
# ============================================================

items = [3, 1, 2, 1]

items.append(5)        # append(x): add one item at the end
items.extend([6, 7])   # extend(iterable): add multiple items
items.insert(1, 99)    # insert(index, value): insert at position
print(items)

items.remove(99)       # remove(value): removes first matching value
last_item = items.pop()# pop(): removes and returns last item
chosen = items.pop(0)  # pop(index): removes item at index
print(items, last_item, chosen)

print(items.index(1))  # index(value): index of first match
print(items.count(1))  # count(value): number of matches
items.sort()           # sort(): sorts the same list
items.reverse()        # reverse(): reverses the same list
copy_items = items.copy()  # copy(): shallow copy
items.clear()          # clear(): removes all items
print(copy_items)

# Important differences:
# sorted(my_list) returns a new sorted list.
# my_list.sort() changes the original list and returns None.
# remove(value) removes by value; pop(index) removes by index.

# List slicing and membership
nums = [10, 20, 30, 40, 50]
print(nums[1:4])
print(nums[::-1])
print(30 in nums)
print(99 not in nums)

# List comprehension
squares = [x * x for x in range(1, 6)]
evens = [x for x in range(1, 11) if x % 2 == 0]
print(squares, evens)

# Remove duplicates while preserving order
values = [1, 2, 1, 3, 2, 4]
unique_values = list(dict.fromkeys(values))
print(unique_values)

# Second-largest DISTINCT value
values = [1, 5, 3, 5, 4]
distinct = list(set(values))
distinct.sort()
if len(distinct) >= 2:
    print(distinct[-2])


# ============================================================
# 4. TUPLE METHODS
# Tuples are ordered but immutable.
# ============================================================

point = (10, 20, 10, 30)
print(point.count(10))  # count(value)
print(point.index(20))  # index(value)
print(point[0])
print(len(point))


# ============================================================
# 5. SET METHODS
# Sets store unique items and are unordered.
# ============================================================

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print(a.union(b))                 # union(): all items from both
print(a.intersection(b))          # intersection(): common items
print(a.difference(b))            # difference(): in a, not in b
print(a.symmetric_difference(b))  # symmetric_difference(): not common
print(a.issubset(b))              # is a subset?
print(a.issuperset(b))            # is a superset?
print(a.isdisjoint(b))            # no common items?

a.add(10)             # add one item
a.update([11, 12])    # update with multiple items
a.discard(100)        # discard: no error if missing
# a.remove(100)       # remove: raises KeyError if missing
removed = a.pop()    # removes an arbitrary item
print(a, removed)
a.clear()             # removes all items

# Set operators: | union, & intersection, - difference, ^ symmetric diff


# ============================================================
# 6. DICTIONARY METHODS
# A dictionary stores key:value pairs. Keys must be unique.
# ============================================================

student = {"name": "Jafar", "age": 19, "branch": "CST"}

print(student["name"])             # access value by key
print(student.get("city"))         # get(): safe access; None if missing
print(student.get("city", "N/A"))  # default if key is missing
print(student.keys())              # all keys
print(student.values())            # all values
print(student.items())             # key-value pairs

student["city"] = "Guwahati"       # add/update key
student.update({"age": 20, "year": 1})  # update multiple pairs
student.setdefault("country", "India")  # add only if key is absent
removed_age = student.pop("age")   # remove key and return value
last_pair = student.popitem()      # remove and return last inserted pair
print(student, removed_age, last_pair)

student_copy = student.copy()      # shallow copy
student.clear()                    # remove all pairs
print(student_copy)

# Loop through a dictionary
marks = {"Maths": 90, "Physics": 85}
for subject, mark in marks.items():
    print(subject, mark)

# Count word frequency
line = "python is fun and python is useful"
frequency = {}
for item in line.split():
    frequency[item] = frequency.get(item, 0) + 1
print(frequency)

# Dictionary comprehension
squares_dict = {x: x * x for x in range(1, 5)}
print(squares_dict)


# ============================================================
# 7. LOOPS AND LOOP HELPERS
# ============================================================

for i in range(1, 6):       # range(start, stop, step); stop excluded
    print(i)

for index, value in enumerate(["a", "b", "c"], start=0):
    print(index, value)     # enumerate gives index and value

for x in [1, 2, 3]:
    print(x)
else:
    print("Loop finished without break")

# while loop
count = 3
while count > 0:
    print(count)
    count -= 1

# break: exits loop; continue: skips current iteration; pass: does nothing
for i in range(5):
    if i == 1:
        continue
    if i == 4:
        break
    print(i)

# zip(): loops through sequences together
names = ["Ali", "Sara"]
scores = [80, 95]
for name, score in zip(names, scores):
    print(name, score)


# ============================================================
# 8. FUNCTIONS, ARGUMENTS, RETURN, LAMBDA, RECURSION
# ============================================================

def greet(name):
    return f"Hello, {name}!"

print(greet("Jafar"))

def add(x, y=0):             # y has a default value
    return x + y

print(add(4, 5))
print(add(4))

def show_details(*args, **kwargs):
    print(args)              # extra positional arguments -> tuple
    print(kwargs)            # extra keyword arguments -> dictionary

show_details(1, 2, name="Jafar", age=19)

square = lambda x: x * x     # small anonymous function
print(square(5))

# map(): transform every item
numbers = [1, 2, 3, 4]
print(list(map(lambda x: x * 2, numbers)))

# filter(): keep items that satisfy a condition
print(list(filter(lambda x: x % 2 == 0, numbers)))

# reduce(): combine items into one result
from functools import reduce
print(reduce(lambda x, y: x + y, numbers))

# Recursion: a function calls itself; it needs a base case.
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

print(factorial(5))

# Fibonacci sequence using a loop
def fibonacci(count):
    sequence = []
    a, b = 0, 1
    for _ in range(count):
        sequence.append(a)
        a, b = b, a + b
    return sequence

print(fibonacci(8))


# ============================================================
# 9. EXCEPTION HANDLING
# ============================================================

try:
    number = int("123")
    print(number)
except ValueError:
    print("Input was not a valid integer.")
else:
    print("No exception occurred.")
finally:
    print("This block always runs.")

# raise: deliberately raise an exception
def check_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative.")
    return age

# Use: check_age(-1)  # raises ValueError


# ============================================================
# 10. FILE HANDLING
# ============================================================

# Modes:
# "r" = read; "w" = write/overwrite; "a" = append; "x" = create new.
# with automatically closes the file.

with open("example.txt", "w", encoding="utf-8") as file:
    file.write("Hello Python\n")
    file.write("Learning file handling.")

with open("example.txt", "r", encoding="utf-8") as file:
    print(file.read())       # read all content

with open("example.txt", "r", encoding="utf-8") as file:
    print(file.readline())   # read one line
    print(file.readlines())  # remaining lines as a list

with open("example.txt", "a", encoding="utf-8") as file:
    file.write("\nThis line is appended.")

with open("example.txt", "r", encoding="utf-8") as file:
    print(file.tell())       # current cursor position
    print(file.read(5))      # read 5 characters
    file.seek(0)             # move cursor to position 0
    print(file.read())


# ============================================================
# 11. OS AND SHUTIL MODULES
# These examples operate in the current working directory.
# ============================================================

import os
import shutil

print(os.getcwd())           # current working directory
print(os.listdir("."))       # files/folders in current directory
print(os.path.exists("example.txt"))  # does path exist?
print(os.path.isfile("example.txt"))  # is it a file?
print(os.path.isdir("."))    # is it a directory?
print(os.path.splitext("photo.png"))  # split name and extension

# os.mkdir("new_folder")     # create one folder
# os.makedirs("parent/child", exist_ok=True)  # create nested folders
# os.rename("old.txt", "new.txt")             # rename/move
# os.remove("new.txt")                        # delete a file
# os.rmdir("empty_folder")                    # delete an empty folder
# os.chdir("some_folder")                     # change working directory

# shutil.copy("source.txt", "copy.txt")       # copy a file
# shutil.copytree("source_folder", "copy_folder")  # copy a folder
# shutil.move("copy.txt", "destination.txt")  # move a file/folder
# shutil.rmtree("copy_folder")                # delete folder and contents
# Be careful: deletion methods can permanently remove data.


# ============================================================
# 12. MODULES: math, random, string, datetime, time
# ============================================================

import math
import random
import string
from datetime import date, time, datetime
import time as time_module

print(math.sqrt(16))         # square root
print(math.floor(4.8))       # round down
print(math.ceil(4.2))        # round up
print(math.pi)               # pi constant
print(math.log2(8))          # logarithm base 2

print(random.randint(1, 10)) # random integer, inclusive endpoints
print(random.choice(["snake", "water", "gun"]))  # choose one item
print(random.choices(string.ascii_letters, k=3))  # choose k items; repeats allowed
print(string.ascii_lowercase)
print(string.ascii_uppercase)
print(string.ascii_letters)
print(string.digits)
print(string.punctuation)

print(date.today())          # today's date
print(datetime.now())        # current date and time
print(time(14, 30))          # time object

# time_module.sleep(2)       # pause for 2 seconds
print(time_module.time())    # seconds since epoch
print(time_module.strftime("%Y-%m-%d %H:%M:%S",
                           time_module.localtime()))


# ============================================================
# 13. OBJECT-ORIENTED PROGRAMMING (OOP)
# ============================================================

class Person:
    species = "Human"                    # class variable

    def __init__(self, name, age):       # constructor
        self.name = name                 # instance variables
        self.age = age

    def introduce(self):                 # instance method
        return f"{self.name}, age {self.age}"

    @classmethod
    def change_species(cls, new_species):
        cls.species = new_species        # works with the class

    @staticmethod
    def is_adult(age):
        return age >= 18                 # no self or cls needed

person1 = Person("Jafar", 19)
print(person1.introduce())
print(Person.is_adult(19))
Person.change_species("Homo sapiens")
print(Person.species)

# Property: access a method like an attribute
class Temperature:
    def __init__(self, celsius):
        self._celsius = celsius

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("Below absolute zero.")
        self._celsius = value

temp = Temperature(25)
print(temp.celsius)
temp.celsius = 30
print(temp.celsius)

# Inheritance and super()
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "Some sound"

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed

    def speak(self):                     # method overriding
        return "Woof!"

dog = Dog("Tommy", "Labrador")
print(dog.name, dog.breed, dog.speak())
print(Dog.mro())                         # method resolution order

# Operator overloading: define how + works for your class
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f"({self.x}, {self.y})"

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

v1 = Vector(2, 3)
v2 = Vector(4, 5)
print(v1 + v2)

# Useful object inspection
print(person1.__dict__)  # instance attributes as a dictionary
print(dir(person1))      # available attributes and methods


# ============================================================
# 14. DECORATORS
# A decorator wraps a function to add behaviour.
# ============================================================

def announce(function):
    def wrapper(*args, **kwargs):
        print("Starting function")
        result = function(*args, **kwargs)
        print("Function finished")
        return result
    return wrapper

@announce
def say_hello(name):
    print(f"Hello, {name}!")

say_hello("Jafar")


# ============================================================
# 15. COMMAND-LINE ARGUMENTS WITH argparse
# ============================================================

# Save this section in a separate script if you want to run it from PowerShell.
#
# import argparse
# parser = argparse.ArgumentParser(description="Simple calculator")
# parser.add_argument("--x", type=float, required=True)
# parser.add_argument("--y", type=float, required=True)
# parser.add_argument("--operation", choices=["add", "sub", "mul", "div"],
#                     default="add")
# args = parser.parse_args()
#
# if args.operation == "add":
#     answer = args.x + args.y
# elif args.operation == "sub":
#     answer = args.x - args.y
# elif args.operation == "mul":
#     answer = args.x * args.y
# else:
#     answer = args.x / args.y
# print(answer)
#
# Example:
# python calculator.py --x 7 --y 8 --operation add


# ============================================================
# 16. WALRUS OPERATOR :=
# Assigns a value inside an expression.
# ============================================================

# while (entry := input("Type quit to stop: ")) != "quit":
#     print("You typed:", entry)


# ============================================================
# 17. EXTERNAL LIBRARIES FROM YOUR NOTES
# ============================================================

# requests: make HTTP requests (install with: python -m pip install requests)
# from bs4 import BeautifulSoup
# import requests
# response = requests.get("https://example.com", timeout=10)
# response.raise_for_status()
# soup = BeautifulSoup(response.text, "html.parser")
# print(soup.title.get_text(strip=True))
#
# Common requests response attributes/methods:
# response.status_code  -> HTTP status code
# response.text         -> response body as text
# response.json()       -> parse JSON response
# response.raise_for_status() -> raise error for unsuccessful HTTP status
#
# BeautifulSoup:
# soup.find("h2")       -> first matching element
# soup.find_all("h2")   -> all matching elements
# element.get_text()    -> text inside an element
# soup.prettify()       -> formatted HTML
#
# Keep API keys secret. Do not put real keys in public GitHub repositories.


# ============================================================
# 18. QUICK DIFFERENCE TABLE (READ THE COMMENTS)
# ============================================================

# append(x)        -> add one item to a list
# extend(items)    -> add several items to a list
# insert(i, x)     -> insert at a particular index
# remove(x)        -> remove by value
# pop(i)           -> remove and return by index (last item by default)
#
# sort()           -> changes original list; returns None
# sorted(x)        -> returns a new sorted list
#
# split()          -> string to list
# join()           -> list/iterable of strings to string
#
# find(x)          -> index or -1 when not found
# index(x)         -> index; raises ValueError when not found
#
# remove(x) on set -> error if absent
# discard(x)       -> no error if absent
#
# ==               -> compare values
# is               -> compare object identity (same object?)
#
# read()           -> read file content
# readline()       -> read one line
# readlines()      -> read lines into a list
# tell()           -> current file cursor position
# seek(n)          -> move file cursor to position n
#
# self             -> current object/instance
# cls              -> current class in a class method
# @staticmethod    -> method that needs neither self nor cls
# @classmethod     -> method that receives cls
# @property        -> access a method using attribute syntax
# super()          -> access parent-class behaviour
