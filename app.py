floor_division = 22 // 3
print(floor_division)

exponentiation = 2 ** 3
print(exponentiation)


# this is a commment
"""
Python is a high-level programming language created by Guido van Rossum and first
released in 1991. Its reputation is growing, as today, various training institutes are
covering the language as part of their data science prospectus.
"""

"""
This is a multi-line string/ comment

"""

# VARIABLES: host references to something stored in memory
age = 12 # variable
name = "John Doe"
name = "Michael Angelo" # variable overriding
weight = 20.5
output =""  

 
"""
DATA TYPES:
    - NUMBERS: integers, float, complex
    - TEXT: strings str()
    - LIST:list, set, tuple, dictioary
"""

# integer: int()
numberOne = 20 # integer
output = type(numberOne) # checking the data type
 
numberTwo = 100000000000000
output = type(numberTwo)

output = numberOne
output = numberTwo

"""
ARITHMETIC OPERATIONS:
    - addition(+)
    - subtraction(-)
    - multiplication(*)
    - division(/)
    - power(**)
    - floor division(//)
    - modulus(%)(remainder)
"""

"""
ASSIGNMENT OPERATORS: 
    =, +=, *=, /=, **=, //=, %= 
"""

x = 10 
# x = x + 1 # addition
# x +=1 # same as  x = x-1
# x -= 1 # same as x = x-1
x *= 3 # same as x = x * 3
x /=3 # same as x = x / 3
x //=3 # same as x = x // 3
x **=3 # same as x = x ** 3
x %=3 # same as x = x % 3 


output = x









# not equal to: !=
# greater than: >   
# less than: <
# greater than or equal to: >=
# less than or equal to: <=

x = 100
y = 90

output = x > y
output = x < y
output = x >= y
output = x <= y
output = x != y


"""
boolean operators: 
    - and
    - or
    - not
"""
age = 20
weight= 50
"""
BOOLEAN OPERATORS: 
    - and 
    - or 
    - not

"""
fruit = "orange"
weather = "sunny"
output = (fruit == "orange") and (weather != "rainy") # true and false

age = 12
weight = 20.5

output = (age>18) and (weight<10) # false and false
output = (age<18) or (weight<10) # true or false => True
output = not ((age<18) or (weight<10)) # true or false => True


names = "Chronicles of Narnia"
output = names.upper() # method to convert to uppercase
output = names.lower() # method to convert to lowercase
output = names.find("Narnia") # method to find a substring in a string
output = names[14:]
output = names.count("a") # method to count the number of times a substring appears in a string





# uses of a function
# defining a function
# greet is the name of the function
def greet(name):
    return f"Hello {name}, welcome to Python programming"   # also same as saying print(f"Hello {name}, welcome to Python programming")
    # calling a function
output = greet(input("Enter your name: "))  # also like greet() alone without any input in it but already defined name




def washDishes():
    print("soak the dishes")
    print("apply soap to the dishes")
    print("rinse the dishes")

def morningRoutine():
    print("wake up")
    print("brush your teeth")
    print("take a bath")
    washDishes() # calling the washDishes function inside the morningRoutine function
    print("have breakfast")



def prepareEggs():
    morningRoutine() # calling the morningRoutine function inside the prepareEggs function
    print("break the eggs")
    print("add salt and pepper")
    print("whisk the eggs")
    print("pour the eggs into a pan")
    print("cook the eggs")
    print("EAT!!!")

# parametized functions
def add(x, y):
    total = int(x) + int(y)
    return total

total = add(input("Enter the first number: "), input("Enter the second number: "))
# to input the def parameters words in it we use comma to separate the parameters in the input function
print(total) # standard output



