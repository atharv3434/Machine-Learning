class Person:
    def __init__(self, name, age, city):
        self.name = name
        self.age = age
        self.city = city

    def displayDetails(self):
        print(f"Name: {self.name}, Age: {self.age}, City: {self.city}")
