print("Let's Calculate")
num1 = int(input("Enter first number: "))
opr = input("Enter the operation: ")
num2 = int(input("Enter Second number: "))
if opr=="+":
    print("Addition:",num1+num2)
elif opr=="-":
    print("Subtraction:",num1-num2)
elif opr=="*":
    print("Multiply:",num1*num2)
elif opr=="/":
    print("Division:",num1/num2)
else:
    print("Invalid Input")        