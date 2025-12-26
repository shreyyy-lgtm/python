class Complex:
     def __init__(self,real,img):
         self.real=real
         self.img=img

     def shownumber(self):
         print(self.real,"+",self.img,"i")
         
     def __add__(self, num2):
         newreal=self.real+num2.real            #dunder function
         newimg=self.img+num2.img           #q ki hum 
         return Complex(newreal,newimg)


     def __sub__(self, num2):
         newreal=self.real-num2.real         #dunder function
         newimg=self.img-num2.img
         return Complex(newreal,newimg)
            
         
num1=Complex(1,3)  
num1.shownumber()

num2=Complex(2,4)
num2.shownumber()

num3 =num1+num2
num3.shownumber()