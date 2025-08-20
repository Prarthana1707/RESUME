class Vehicle:
  
    
    def make_sound(self):
        print("This is a vehicle")
class Car(Vehicle):
    
    def make_sound(self):
        super().make_sound()
        print("this is a car")
    

c=Car()
v=Vehicle()
v.make_sound()
c.make_sound()

