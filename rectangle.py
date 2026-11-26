def area(l, b):
    return l * b

def perimeter(l, b):
    return 2 * (l + b)

l = float(input("Enter length rec: "))
b = float(input("Enter breadth rec: "))

print("Area =", area(l, b))
print("Perimeter =", perimeter(l, b))
