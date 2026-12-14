from abc import ABC, abstractmethod
import inspect 




class Animal(ABC):
    def __init__(self, name, habitat):
        self.name = name
        self.habitat = habitat

    def display(self):
        print(f"Name:{self.name}  Habitat: {self.habitat}")

        @abstractmethod
        def speak(self):
            pass

class Dog(Animal):
    def __init__(self, name, habitat, breed):
        Animal.__init__(self, name, habitat)
        self.breed = breed 

    def speak(self):
        print (f"{self.name} ({self.breed}) says: Ruff! Ruff!")

dog_name = input("Name of the dog?")
show =(dog_name, "Home", "Labrador")

my_dog = Dog("name", "habitat", "breed")        

my_dog.speak()