class circle:
       
    def __init__(self,raduis):
        self.radius=raduis
        
    def area (self):
        return 3.14*self.radius*self.radius
    
    def perimerter(self):
        return 2*3.14*self.radius

c1=circle(int(input("enter the radius of circle: ")))
c2=input("enter what you want to calculate area/perimeter: ")
if c2 == "area":
    print(c1.area())
elif c2 == "perimeter":
    print(c1.perimerter()) 
