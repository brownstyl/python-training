#using rand function/module

from random import randint, randrange

for i in range(10):
    print(randint(1, 10), end=' ')
print()


#to know your operating system you can run these command.
from platform import platform

print(platform())
print(platform(1))
print(platform(0, 1))

# want to print a generic name of the processor that runs on your OS use this.
from platform import machine
print(machine())

"""to know just the system and nothing more run this"""
from platform import system, version

print(version())
print(system())

#when you wann print every kinda module you'll use across your code you can as well view those module using the codes below.
import os

print(dir(os))