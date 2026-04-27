y=input("do you need any calculation: " + "YES/NO: ")
while(y!='NO' and y!='no'):
    a= int(input("Enter the first number: "))
    b= int(input("Enter the second number: "))
    c= input("which operator " + " + " + " - " + " / " + " * or %: ")
    if(c=="+"):
        print(a+b)
    elif(c=="-"):
        print(a-b)
    elif(c=="/"):
        if b != 0:
            print(a/b)
        else:
            print("Error: Division by zero is not allowed.")
    elif(c=="*"):
        print(a*b)
    elif(c=="%"):
        print(a%b)
    else:
        print("Wrong Choice")
    y=input("You want again: ")


