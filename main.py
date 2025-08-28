class Cat:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    #Create a method to display the information about the cat
    def info(self):
        print(f"I am a cat. My name is {self.name} and I am {self.age} years old.")
    def make_sound(self):
        print("meow")
class Dog:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    #Create a method to display the information about the dog
    def info(self):
        print(f"I am a dog. My name is {self.name} and I am {self.age} years old.")
    def make_sound(self):
        print("bark")
#Create an object for each class
cat1=Cat("Garfield",4)
dog1=Dog("Sniffles",5)
#Loop to run the methods
for animal in(cat1,dog1):
    animal.make_sound()
    animal.info()
