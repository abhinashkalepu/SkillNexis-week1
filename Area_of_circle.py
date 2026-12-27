import math


def circle_area(radius: float) -> float:
    return math.pi * (radius ** 2)


radius = float(input("Enter the radius of the circle: "))
if radius < 0:
    print("Radius cannot be negative.")
else:
    print(f"Area of the circle: {circle_area(radius):.2f}")