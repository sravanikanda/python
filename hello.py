print("hello world")
# print is a function that outputs the specified message to the console. In this case, it will print "hello world" when the code is executed.
# \n is a newline character that creates a new line after the message is printed. However, in this code snippet, it is not necessary as the print function already adds a new line by default.
print("hello \n world")

#character set
# In Python, you can use various character sets to represent different types of characters. The most common character set is ASCII, which includes basic English letters, digits, and symbols. However, Python also supports Unicode, which allows for a much wider range of characters from different languages and scripts.
#also whitespace characters such as spaces, tabs, and newlines are considered part of the character set and can be used in strings. For example, you can use a tab character (\t) to create a tab space in a string, or a newline character (\n) to create a new line.
#variables
#in computer programming, a variable is a named storage location that holds a value. It allows you to store and manipulate data in your program. In Python, you can create a variable by assigning a value to it using the equals sign (=). For example:
x = 10
y = "Hello, World!"
#these values are stored in memory and can be accessed and modified throughout the program. Variables can hold different types of data, such as numbers, strings, lists, and more. They are essential for performing calculations, storing user input, and managing data in your programs.
print("The value of x is:", x)
print("The value of x is:", x-5) #op-5
#indentation
# In Python, indentation is used to define the scope of loops, functions, and other code    
#identifiers
# In Python, an identifier is a name used to identify a variable, function, class,  module, or other object. It must follow certain rules:
#1. An identifier can only contain letters (a-z, A-Z), digits (0-9), and underscores (_).
#2. An identifier cannot start with a digit.   
#3. An identifier cannot be a reserved keyword in Python (e.g., if, else, while, for, etc.).
#4. An identifier is case-sensitive, meaning that "myVariable" and "myvariable" are considered different identifiers.
#5. It is recommended to use meaningful names for identifiers to improve code readability and maintainability

#data types
# In Python, there are several built-in data types that you can use to store and manipulate different kinds of data. Some of the most common data types include:
#1. int: Represents integer numbers (e.g., 1, 42, -5).
#2. float: Represents floating-point numbers (e.g., 3.14, -0.001).
#3. str: Represents strings, which are sequences of characters (e.g., "Hello, World!").
#4. bool: Represents boolean values, which can be either True or False.     
#5. none: Represents the absence of a value or a null value. It is often used to indicate that a variable has no value or that a function does not return anything.

print(type(x)) #int
print(type(y)) #str
#type() is a built-in function in Python that returns the type of an object. In this case, it will return <class 'int'> for the variable x and <class 'str'> for the variable y, indicating that x is an integer and y is a string.
isPrime =True
print(type(isPrime)) #<class 'bool'>

#keywords
# In Python, keywords are reserved words that have a special meaning and cannot be used as identifiers (variable names, function names, etc.). They are part of the syntax of the language and are used to define the structure and behavior of the code. Some common keywords in Python include:
#1. if: Used for conditional statements.
#2. else: Used in conjunction with if to provide an alternative block of code to execute if the condition is not met.
#3. while: Used for creating loops that execute a block of code as long as a certain condition is true.
#4. for: Used for creating loops that iterate over a sequence (e.g., list, tuple, string).
#5. def: Used to define a function.   etc

#style guide
#tot_price=100  (snake_case)
#totPrice=100  (camelCase)
#TotPrice=100  (PascalCase)

#operators
# In Python, operators are special symbols that perform specific operations on one or more operands (values). Some common types of operators include:
#1. Arithmetic operators: + (addition), - (subtraction), * (multiplication), / (division), % (modulus), ** (exponentiation), // (floor division).
#2. Comparison/Relational operators: == (equal to), != (not equal to), > (greater than), < (less than), >= (greater than or equal to), <= (less than or equal to).
#3. Logical operators: and, or, not.    
#4. Assignment operators: = (assignment), += (add and assign), -= (subtract and assign), *= (multiply and assign), /= (divide and assign), %= (modulus and assign).
#5. Bitwise operators: & (bitwise AND), | (bitwise OR), ^ (bitwise XOR), ~ (bitwise NOT), << (left shift), >> (right shift).    
a = 10  
b = 5
print(a+b)  # Output: 15 (addition)
print(a-b)  # Output: 5 (subtraction)
print(a*b)  # Output: 50 (multiplication)
print(a/b)  # Output: 2.0 (division)
print(a%b)  # Output: 0 (modulus)
print(a**b)  # Output: 100000 (exponentiation)
print(a//b)  # Output: 2 (floor division)

print(a==b)  # Output: False (equal to)
print(a!=b)  # Output: True (not equal to)
print(a>b)   # Output: True (greater than)
print(a<b)   # Output: False (less than)
print(a>=b)  # Output: True (greater than or equal to)
print(a<=b)  # Output: False (less than or equal to)

print(a>5 and b<10)  # Output: True (logical AND)
print(a>5 or b>10)   # Output: True (logical OR)
print(not(a>5))      # Output: False (logical NOT)

#operator precedence
# In Python, operator precedence determines the order in which operators are evaluated in an expression. Operators with higher precedence are evaluated before operators with lower precedence. 
# For example, in the expression 3 + 4 * 2, the multiplication operator (*) has higher precedence than the addition operator (+), so the multiplication is performed first, resulting in 3 + (4 * 2) = 3 + 8 = 11. If you want to change the order of evaluation, you can use parentheses to group the operators and operands. 
# For example, (3 + 4) * 2 would evaluate the addition first, resulting in (7) * 2 = 14.
# The operator precedence in Python, from highest to lowest, is as follows:
#1. Parentheses: ()
#2. Exponentiation: **
#3. Unary operators: +, -, ~
#4. Multiplication, Division, Floor Division, Modulus: *, /, //, %
#5. Addition, Subtraction: +, -
#6. Bitwise Shift Operators: <<, >>
#7. Bitwise AND: &
#8. Bitwise XOR: ^
#9. Bitwise OR: |
#10. Comparison Operators: ==, !=, <, >, <=, >=
#11. Assignment Operators: =, +=, -=, *=, /=, //=, %=, **=
#12. Logical NOT: not
#13. Logical AND: and
#14. Logical OR: or

#left to right associativity
# In Python, most operators are left-associative, which means that when multiple operators of the same precedence level appear in an expression, they are evaluated from left to right. 
# For example, in the expression 5 - 3 - 2, the subtraction operator (-) is left-associative, so the expression is evaluated as (5 - 3) - 2, resulting in 0. However, there are some operators that are right-associative, such as the exponentiation operator (**). In the expression 2 ** 3 ** 2, the exponentiation operator is right-associative, so it is evaluated as 2 ** (3 ** 2), resulting in 512.


#type conversion (implicit and explicit)
# In Python, type conversion (also known as type casting) is the process of converting a value from one data type to another. This can be done using built-in functions such as int(), float(), str(), bool(), etc. For example:
#type conversion(implicit)
# In Python, implicit type conversion (also known as coercion) occurs when the interpreter automatically converts one data type to another during an operation. This usually happens when you perform operations on mixed data types. For example:

x = 10
y = float(x)  # Convert integer to float
z = str(y)    # Convert float to string
