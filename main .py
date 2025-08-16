import math

# Story introduction
print("Tasha is teaching maths to a class teacher of grade 10.")
print("Students are facing difficulty in solving the circle problem.")
print("So for a better understanding of students, she created a Python function to calculate the circumference of a circle.\n")

# Function to calculate circumference
def calculate_circumference(radius):
    circumference = math.pi * 2 * radius
    return circumference

# Ask user for radius
radius = float(input("Enter the radius of the circle: "))

# Calculate and display result
circumference = calculate_circumference(radius)
print(f"\nThe circumference of the circle with radius {radius} is {circumference:.2f}")