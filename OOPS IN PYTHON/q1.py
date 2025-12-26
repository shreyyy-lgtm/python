class Student:
    
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
        
        
    def get_avg(self):
        
        avg=sum(self.marks)/len(self.marks)
        print("hi",self.name,"your average is:",avg)

s1=Student("shreya",[99 ,98 ,97]) # type: ignore
s1.get_avg()