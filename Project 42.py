class robot:
    def __init__(self, name, color, weight):
        self.name = name
        self.color = color
        self.weight = weight

    def sing(self, song):
        return "{} is singing {}".format(self.name, song)

    def dance(self):
        return "{} is dancing".format(self.name)

robot1 = robot("Tom", "red", 30)
robot2 = robot("Jerry", "blue", 25)

print("{} is {} and weighs {} kg ".format(robot1.name, robot1.color, robot1.weight))
print(robot1.sing("doo be doo be doo"))
print("{} is {} and weighs {} kg ".format(robot2.name, robot2.color, robot2.weight))
print(robot2.dance())
