print("-------------------------------------")
print("------Area of Circle calculator------")
print("-------------------------------------")
user_input = (input("Enter the radius of a circle: "))
parts = user_input.split()
radius = float(parts[0])
unit = parts[1]
area = 3.14 * radius**2
print(f"the area of the circle is: {area:.2f} {unit}")