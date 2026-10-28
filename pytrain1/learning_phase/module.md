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

# what does if __name__ ==  "__main__": means
*this is importanr pattern when  writing reusable modules*

if that particular line of code is in your code just know that when you run that file of code directly, python sets it's special vairable  __name__ to "__main__". then  any other code that is benith it runs
**so therefore when another file imports that particular file where you had that __init__ so the module name changes and becomes the original module the person imported from the file so that block doesnt run. and avoid you running that file automatically when imported.*

# package 
*package is related to module but they are never identical that means they dont do same work but related to do same kind of job on the field*

* __init__.py is often used to mark a directory as a regular package and can also define package initialization behavior.

# NOTICE 
#something important that we have to know about python is that. 
* when trying to import from an upper chamber (a parent folder) into a child folder [`you must opt ouuta that folder on the command line and be on the parent folder`] and also you should take `note` that once you're still in that child's folder and you try to run it from there, it will crash example `python3 add_balance.py` this happened because pytho loses track of where the parent folder is to make it work
run it by going back to the main parent folder `python3 -m pytrain.learning_phase.mod1`


