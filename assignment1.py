a=int(input("Enter the first number:"))
b=int(input("Enter the second number:"))
operation=input("Enter an operator(+,-,*,/)")
if operation == "+":
    c=a+b
elif operation =="-":
    c=a-b
elif operation =="*":
    c=a*b
elif operation =="/":
    if b != 0:
        c=a/b
    else:
        c=("Error")
else:
    c=("Invalid")

print("OUTPUT",c)