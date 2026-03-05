class Robot:

    species = "Robot"

    def __init__(self, name, age):
        self.name = name
        self.age = age

Tom = Robot("Tom", 5 )
Jerry = Robot("Jerry", 3)

print("Tom is a {}".format(Tom.species))
print("Jerry is a {}".format(Jerry.species))

print("{} is {} Years old".format(Tom.name, Tom.age))
print("{} is {} Years old". format(Jerry.name, Jerry.age))

