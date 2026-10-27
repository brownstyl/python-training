class Dog:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed
        self.can_bite = True
        self.is_hungry = True
    
    def bark(self):
        return f"the dog {self.name} shouts woof! woof!"
    
    def chop(self):
        return f"i have eaten today on {self.breed}"
print(Dog.bark("dogglass"))

