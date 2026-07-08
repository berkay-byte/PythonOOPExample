#ABSTRACT METHOD
from abc import ABC, abstractmethod

class Humanity(ABC):
    @abstractmethod
    def maxIq(self):
        pass

class Person(Humanity): # Sınıf adını tekil (Person) yapmak daha mantıklı
    def __init__(self, name, iq_level):
        self.name = name
        self.iq_level = iq_level

    def maxIq(self):
		print(f"{self.name} has {self.iq_level} IQ")

# Kullanım:
einstein = Person("Einstein", 190)
einstein.maxIq()

tesla = Person("Tesla", 185)
tesla.maxIq()