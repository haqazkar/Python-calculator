def add(num1,num2):
    return num1 + num2
def sub(num1,num2):
    return num1 - num2
def multiply(num1,num2):
    return num1 * num2
def divide(num1,num2):
    return num1 / num2
def avg(num1,num2):
    return (num1 + num2)/2
    
print("Select your Operation:\n"\
"1. Addition\n"\
"2. Subtraction\n"\
"3. Multiply\n"\
"4. Divide\n"\
"5. Average\n")

s = (int(input("Select your Operation: 1,2,3,4,5: ")))

num1 = int(input("Enter First number: "))
num2 = int(input("Enter second number: "))

if s == 1:
    print(num1,"+",num2,"=",add(num1,num2))
elif s == 2:
    print(num1,"-",num2,"=",sub(num1,num2))
elif s == 3:
    print(num1,"*",num2,"=",multiply(num1,num2))
elif s == 4:
    print(num1,"/",num2,"=",divide(num1,num2))
elif s == 5:
    print("(",num1,"+",num2,")","/","2" "=" ,avg(num1,num2))
    
else:
    print("Invalid Operation! Select again!")