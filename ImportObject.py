from ObjectClass import Car 

car1 = Car("Toyota", "Camry", 2020, "Red")
car2 = Car("Honda", "Civic", 2019, "Blue")
print(car1.make)  # Output: Toyota
print(car1.model)
print(car1.year)
print(car1.color)
car1.stop()

print(car2.make)  # Output: Honda
print(car2.model)
car2.drive()
