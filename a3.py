fn = float(input("enter the first number:"))
sn = float(input("enter the second number:"))
choice = input("enter the operation you want to perform: \n1 for addition \n2 for subtraction \n3 for multiplication \n4 for division")
if choice == "1":
    print("the sum is:",fn+sn)
elif choice == "2":
    print("the difference is:",fn-sn)
elif choice == "3":
    print("the product is:",fn*sn)
elif choice == "4":
    if sn != 0:
        print("the quotient is:",fn/sn)
    else:
        print("division by zero is not allowed")   