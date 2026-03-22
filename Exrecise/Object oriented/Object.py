from car import Car


car1 = Car("BMW", 2024, "yellow", False)
car2 = Car("Ford", 2017, "blue", True)

print(car2.model)
print(car1.year)
print(car2.color)
print(car2.for_sale)

car2.drive()
car2.stop()

car1.drive()
car1.stop()

print("")
car1.describe()
car2.describe()