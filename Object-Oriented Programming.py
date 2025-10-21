class vehicle:
    def __init__(self, max_speed, milage):
        self.max_speed = max_speed
        self.milage = milage
modelX = vehicle(240, 18)
print("mdoel max speed:" ,modelX.max_speed)
print("mdoel mailage:" ,modelX.milage)
class parrot:
    species = "bird"
    def __init__(self, name, age):
        self.name = name
        self.age = age
blu = parrot ("blu" , 10)
woo = parrot ("woo" , 15)
print("blu is a {}". format(blu.species))
print("woo is a {}". format(woo.species))
print("{} is {} years old".format( blu.name, blu.age))
print("{} is {} years old".format( woo.name, woo.age))
