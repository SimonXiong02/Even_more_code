#This is a simple geometry module
import math

# Circle
def circle_area(radius):
    #Return the area of a circle
    return math.pi * radius ** 2

def circle_circumference(radius):
    #Return the circumference of a circle
    return 2 * math.pi * radius

#Rectangle
def rectangle_area(length, width):
    #Return the area of a rectangle
    return length * width

def rectangle_perimeter(length, width):
    #Return the perimeter of a rectangle
    return 2 * (length + width)

#Triangle
def triangle_area(base, height):
    #Return the area of a triangle
    return 0.5 * base * height