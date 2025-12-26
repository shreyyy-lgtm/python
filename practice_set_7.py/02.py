n=int(input("enter the number: "))

def convert():
    a=(n*1.8)+32
    return ((n*9/5)+32)
a=convert()
print(f"{round(a , 6)}")