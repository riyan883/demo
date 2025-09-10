import cmath

a = float(input("Enter a: "))
b = float(input("Enter b: "))
c = float(input("Enter c: "))

d = cmath.sqrt(b**2 - 4*a*c)
print("Roots are:", (-b + d)/(2*a), "and", (-b - d)/(2*a))
#hi