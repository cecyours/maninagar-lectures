class Animal:
    def speak(self):
        print("Animal makes a sound")
class Dog(Animal):
    def bark(self):
        print("DOg barks")
        
class Cat(Animal):
    def meaw(self):
        print("cat meaw")

d = Dog()
d.speak()
d.bark()
