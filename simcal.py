num1 = int(input("Enter the first number: "))
operator = (input("Enter operator (+, -, *, /): "))
num2 = int(input("Enter the second number: "))
(input("Enter second number: "))
if operator == "+" :
    print(num1 + num2)
elif operator == "-" :
    print(num1 - num2)
elif operator == "*" :
    print(num1 * num2)    
elif operator == "/" :
    if num2 == 0:
        print("Error: Division by zero is not allowed")  
    else:
        print(num1 / num2)  
else:
    print("Invalid operator")        