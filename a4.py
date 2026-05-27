def add(P,Q):
    return P + Q
def sub(P,Q):
    return P -Q
def multiply(P,Q):
    return P * Q
def divide(P,Q):
    return P / Q
print("please enter the choice:")
print("a. addition")
print("b. subtraction")
print("c. multiplication")
print("d. division")
choice = input("enter your choice(a/b/c/d):")
num1 = float(input("enter the first nummber: "))
num2 = float(input("enter the second number: "))
if choice == 'a':
    print(num1,"+",num2,"=",add(num1,num2))
elif choice == 'b':
    print(num1,"-",num2,"=",sub(num1,num2))
elif choice =='c':
    print(num1,"*",num2,"=",multiply(num1,num2))
elif choice == 'd':
    print(num1,"/",num2,"=",divide(num1,num2))
else:
    print("sorry, thats invalid input")
            
            