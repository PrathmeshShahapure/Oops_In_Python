# super() is a built-in function that lets a subclass call methods from its parent class, without naming the parent directly.
#  Its most common use is calling the parent's __init__ so the parent's setup still runs.

class Animal:
    def __init__(self,name):
        self.name=name

    def speak(self):
        print("All animals makes sounds")

class Dog(Animal):
    def __init__(self, name,breed):
        self.breed=breed
        super().__init__(name)

    def speak(self):
        print("Bhoooooooooo")
        return super().speak()
       
d = Dog("Guddy", "Grey Hound")
print("name ", d.name," and breed ", d.breed)
d.speak()
