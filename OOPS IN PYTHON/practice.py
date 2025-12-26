print("THIS IS A SIMPLE CALCULATOR")


a=int(input("Enter first number: "))
b=int(input("Enter second number: "))
op=input("Enter operation (+, -, *, /): ",)

if op == "+":
    print("the sum is :",a+b)
elif op == "-":
    print("diffrence is", a-b) 
elif op == "*":
    print("product is", a*b)
elif op == "/":
    print("division is", a/b)
else :
    print ("invalid operation")       