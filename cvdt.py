
# Question 1: Write a program to find Perimeter and Area of a Rectangle with integers of Width and Height

Width = int(input("Width and Height of Rectangle : "))
Height = int(input("Width and Height of Rectangle : "))

Perimeter = 2 * (Width + Height)
Area = Width * Height

print("Type of Width and Height of Rectangle : ", type(Width), type(Height))
print("Perimeter of a rectangle is : ", Perimeter)
print("Area of a rectangle is : ", Area)
print("Type of Perimeter and Area of Rectangle : ", type(Perimeter), type(Area))
