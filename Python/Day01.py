# Today we learn variables, data types, operators, taking user input, Experssions(Punctuators) and printing output on screen .

# 1. Printing output on screen in python
'''
To print something on screen we will use print() function which is inbuilt provided by the python 
'''
print("Hello world")
print("My name is Melwin Dsouza")
'''
now if see the output one line prints then on next line the name is printed but what if we needed in one line 
'''
print("Hello Python.", "My name is Programmar")


# 2. Variables in python
'''
Defination : variables are the name of the memory location where data is stored .
Rules : to define and initialize a variable
1. only contains (a-z),(A-Z),(0-9) and (_).
2. cannot start with a digit.
3. cannot be a keyword.
4. case sensitive. ( ex: A and a is diffrent variable )
5. best practise use snake case (ex: user_name )
Syntax: variable_name = value
'''
name = "Melwin"
age = 23
print(name)
print(age)

x,y,z = 10,20,30
a=b=c=10
print(x,y,z)
print(a,b,c)


# 3 Data types in python
'''
Defination: what all types of data that you can store in python.

Primarily there are five types of data are: 
1. Integers
2. Float
3. String
4. Boolean
5. None

You can check the type of data stored in a variable using tyep() in built function provided by the python

'''
a = 12
b = -12
c = 0
print(a, b, c, type(a), type(b), type(c))

a = 12.7
b = -12.7
c = 0.0
print(a, b, c, type(a), type(b), type(c))

name = "Melwin Dsouza"
print(name, type(name))

x = True
y = False
print(x, y, type(x), type(y))

m = None
print(m, type(m))


'''
Question: take two number and display its sum
'''
a = 2
b = 4
sum = a+b
print(sum)


# 4. Operators in python 
'''
In the expression : a + b we have operand as "a" and "b" and operator as "+".

Defination: operators are the special symbols used to perform some operations on operands 

In python we have seven type of operators 

1. Arithmetic operator - (+,-,*,/,//,%,**)
2. Relational operators - (>,<,>=,<=,==,!=)
3. Assignment operators - (=, +=, -=, *=, /=, %=, **=)
4. Logical operators - (and, or, not)
5. Bitwise operators - (&, |, ~, ^)
6. Membership operators - (in, not in)
7. Identity operators - (is, is not)

'''

a = 10
b = 3
print(f"a = {a}")
print(f"b = {b}")
print(f"Addition of a and b is: {a + b}")
print(f"Subtraction of a and b is: {a - b}")
print(f"Multiplication of a and b is: {a * b}")
print(f"Division of a and b is: {a / b}")
print(f"Floor Division of a and b is: {a // b}")
print(f"Modulus of a and b is: {a % b}")
print(f"Exponentiation of a and b is: {a ** b}\n")

x = a
print(f"Assign (x = a): {x}")
x += b
print(f"Add and assign (x += b): {x}")
x -= b
print(f"Subtract and assign (x -= b): {x}")
x *= b
print(f"Multiply and assign (x *= b): {x}")
x /= b
print(f"Divide and assign (x /= b): {x}")
x = a
x //= b
print(f"Floor divide and assign (x //= b): {x}")
x = a
x %= b
print(f"Modulus and assign (x %= b): {x}")
x = a
x **= b
print(f"Exponent and assign (x **= b): {x}\n")


print(f"Equal to (a == b): {a == b}")
print(f"Not equal to (a != b): {a != b}")
print(f"Greater than (a > b): {a > b}")
print(f"Less than (a < b): {a < b}")
print(f"Greater than or equal to (a >= b): {a >= b}")
print(f"Less than or equal to (a <= b): {a <= b}\n")


print(f"Logical AND (a > 5 and b < 5): {a > 5 and b < 5}")
print(f"Logical OR (a > 5 or b > 5): {a > 5 or b > 5}")
print(f"Logical NOT (not(a > 5)): {not(a > 5)}\n")


print("--- 5. Identity Operators ---")
print(f"Is same object (a is b): {a is b}")
print(f"Is not same object (a is not b): {a is not b}\n")


numbers = [1, 3, 5, 10]
print(f"a in numbers: {a in numbers}")
print(f"b not in numbers: {b not in numbers}\n")


print(f"Bitwise AND (a & b): {a & b}")
print(f"Bitwise OR (a | b): {a | b}")
print(f"Bitwise XOR (a ^ b): {a ^ b}")
print(f"Bitwise NOT (~a): {~a}")
print(f"Left Shift (a << b): {a << b}")
print(f"Right Shift (a >> b): {a >> b}")


# 5. Expression (Punctuators)
'''
Definations: Punctuators are symbols to organize sentence structure in programming.
ex: (),{},@,[],# etc

Expression execution:
1. string & numeric value can operate together using *
2. string & string can operate with +
3. numeric values can operate with all arithmetic operators
4. arithmetic expresion with integer and float will result in float
5. result of division of two integers will be a float
6. integer division(//) with float and int will give int displayed as float 
7. remainder is negative when denominator is negative
'''
a, b = 2,3
txt = "@"
print(2*txt*3)

a, b = "2", 3
txt = "@"
print((a+txt)*b)

a, b = 2, 3
c = 4
print(a+b*c)

a, b = 10, 5.0
c=a*b
print(c)

a, b = 1,2
c = a/b
print(c)

a, b = 1.5, 3
c = a//b
print(c) # here the value is roundoff to the number before decimal

a,b = 5, -2
c = a%b
print(c)


# 6. Taking user input from python
'''
for taking user input we make use of the input() function which is inbuilt provided by the python.

syntax : variable_name = input("Enter your message: ")
'''
name = input("Enter your name: ")
print(name)
'''
here we do not mention the type of the variable by default its string. 
but if we want user to input as int, float etc we can mention it .
'''
age = int(input("Enter your age: "))
print(age)