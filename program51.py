class Rectangle:
    def __init__(self):
        self.l = float(input("Enter length: "))
        self.b = float(input("Enter breadth: "))

    def area(self):
        return self.l * self.b

    def perimeter(self):
        return 2 * (self.l + self.b)


r1 = Rectangle()
r2 = Rectangle()

print("Area 1:", r1.area())
print("Perimeter 1:", r1.perimeter())

print("Area 2:", r2.area())
print("Perimeter 2:", r2.perimeter())

if r1.area() > r2.area():
    print("Rectangle 1 is greater")
elif r2.area() > r1.area():
    print("Rectangle 2 is greater")
else:
    print("Both are equal")

