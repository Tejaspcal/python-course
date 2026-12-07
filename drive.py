class Drive:

    def __init__(self, max_speed, milage):

       self.max_speed = max_speed
       self.milage = milage

modelX = Drive(240, 18)

print("Max Speed:", modelX.max_speed)
print("Milage:", modelX.milage)