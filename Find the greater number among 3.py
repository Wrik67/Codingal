a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))
c = int(input("Enter the third number: "))

if a > b and a > c:
    print("First number is the greatest number.")

elif b > a and b > c:
    print("Second number is the greatest number.")

else:
    print("Third number is the greatest number.")