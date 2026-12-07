# Polymorphism (Greek for "many forms") is the ability of a single interface, function, or operator to work with different types of objects, with each type responding in its own way. It's one of the core ideas of object-oriented programming.

# The core idea: you write code that says "do this thing," and the specific behavior depends on what kind of object you're actually dealing with.

class Animal:
    def speak(self):
        pass

class Dog(Animal):
    def speak(self):
        print("Bhooo Bhoo")


class Cat(Animal):
    def speak(self):
        print("Meow Meow")


d=Dog()
d.speak()

c=Cat()
c.speak()