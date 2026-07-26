# 1
# class Athlete:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
#     def introduce(self):
#         print(f"{self.name} is {self.age} years old and is an athlete.")
#
# class Swimmer(Athlete):
#     pass
#
#
# tom = Swimmer("Tom", 22)
# tom.introduce()

# 2
# class Athlete:
#     def __init__(self, name, age, sport):
#         self.name = name
#         self.age = age
#         self.sport=sport
#
#     def describe (self):
#         print(f"{self.name} competes in {self.sport}")
#
# class Runner(Athlete):
#     def __init__(self, name, age):
#         super().__init__(name , age , "Running")
#
# Sara=Runner("sara",25)
# Sara.describe()

# 3
class Athlete:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"{self.name} is {self.age} years old and is an athlete.")


class Cyclist(Athlete):
    def __init__(self, name, age, bike_brand):
        super().__init__(name, age)
        self.bike_brand = bike_brand

    def describe_gear(self):
        print(f"Cyclist {self.name} rides a {self.bike_brand}.")

mike = Cyclist("Mike", 30, "Trek")
mike.introduce()
mike.describe_gear()