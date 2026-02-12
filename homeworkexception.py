try:
    n=int(input("Please enter your age: "))
    if n>120:
        print("You can't be that old")
    
    elif n<5:
        print("You can't be that young")

    elif n%2==0:
        print("Your age is even")

    else:
        print("Your age is odd")

except SyntaxError:
    print("Invalid Input")

except ValueError:
    print("Invalid Input")

finally:
    print("\nThank you for your input")
    

