#CALCULATOR
a= float(input("enter your value:"))
b= float(input("enter your value:"))
op=input("enter performing operator(+,-,%,*,/):")
if op =="+":
    print(a+b)
elif op =="-":
    print(a-b)
elif op =="%":
    print(a%b) 
elif op =="/":
    print(a/b)
else:
    print("INVALID OPERATION")
