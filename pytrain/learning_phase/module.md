# what a module is?
* a module is like an organizer, it helps us organize and reuse codes
***
think of a school system with seperate departments. The asmissions office handles registration, the accounts office handles payments, and the examination office handles results. They work togther, but their responsibilities are organized. 

## therefore python modules allow us to organize code in similar way

*A python module is a file containing python code that can be imported and used by another part of the program*

## A python module commonly has a '[.py]' extention example [calculator.py]

* module: is the file containing the code or block of function
* functions: a reusable block of instructio that perfoms a task
* import: the process of making code from the module available to another part of your program.

## A module in general can contain functions, variables, classes and other executable part of your program.

# why are modules adopted in computer science?
module addresses several problems in software development.
* organization: dividing large projects into smaller files with clear responsibility
* code reuse: when you get to write a function once and be able to import and use it.
* collaboration: different developers can work on seperate parts of a project with clearer boundaries.
* maintainance and testing: a developer can test ans correct component without having to navigate the entire application.

# serveral common ways to import python codes
* method 1: importing the whole module
example  [`import math
    print(math.sqrt(25))`]
**math/sqrt make it possible for one to be able to use functions inside of a module that was exported.***

* method 2: import a specific function j
example [`from math import sqrt    #print(sqrt(25))`]
**now it is possible to use square root (sqrt) directly and it is useful when you only need few names or functions  from that particular module.

* method 3: import with an alias 
example: [`import math as m    #print(m.sqrt(25))`]
**the name [m] is used in place of math in the file. and elias can be convinient when the original  name is too long

* method 4: import serveral functions
examples: [`from math import sqrt, factorial  #print(sqrt(25), #print(factorial(25)))`]
**in this stage you are only importing the functions you wanna use in one line.

