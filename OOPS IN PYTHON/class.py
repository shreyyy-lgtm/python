# class student:

#     college_name="abc college" #same for everyone 
#     # default constructor
#     def __init__(self):
#        pass
#     # parameterized constructor
#     # parameterized constructor vo constructor hote hai jisme self ke alawa bhi parameters hote hai jo hum khud dete hai 
#     def __init__(self,fullname,marks,age) :      
#        self.name=fullname #different for everyone
#        self.marks=marks #different for everyone
#        self.age=age
#        print("adding the student into database")
    
    
    
#     def welcome(self):
#         print("welcome student",self.name)
        
#     @staticmethod
#     def hello(): #static method which does not use any parameter ALSO KNOWN AS DECORATOR         
#      print("hello student")

# s1=student("shreya",89,20)  #create an object of class student
# print(s1.name)  #output: shreya     
# print(s1.marks)  #output: 89
# print(s1.age,s1.college_name,)  #output: 20
# s1.welcome()

# s2=student("venu",95,21)
# print(s2.name)             #always object has higher precedence than class attribute
# print(s2.marks)
# print(s2.age,s2.college_name)

# s1.hello()  #static method called using object

 #______________________________________________________________
 
# class account:
#      def __init__(self,account_number,password):
#             self.account_number=account_number
#             self.__password=password  #private attribute



# class person:
     
#      name = "unknown"
     
#      @classmethod
#      def changename(cls,name):
#           cls.name= name           
          
# p1= person()
# p1.changename("shreya")
# print(p1.name)  
# print(person.name) #directly parent class name se bhi access kar sakte hai aur change bhi kar sakthe hai 



class student:
      def __init__(self,chem,bio,maths):
          self.chem=chem
          self.bio=bio
          self.maths=maths
          
          
      @property #decorator jo method ko property bana deta hai 
      def calcpercentage(self):
               return str((self.chem + self.bio + self.maths)/3) + "%"
          
stu1= student (90, 80 ,70)
print(stu1.calcpercentage)
stu1.chem=98
print(stu1.calcpercentage)