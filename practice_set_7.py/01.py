a=int(input("enter the number: "))
b=int(input("enter the number: "))
c=int(input("enter the number: "))

def greatest():
    if(a>b and a>c):
        return(a)
    elif(b>a and b>c):
        return(b)
    elif(c>a and c>b): 
        return(c)
print("the greatest number is ",greatest())    
               