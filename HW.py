import math

def calculate_trigonometric_values(angle_degrees):
    angle_radians = math.radians(angle_degrees)
    
    sin_value = math.sin(angle_radians)
    cos_value = math.cos(angle_radians)
    tan_value = math.tan(angle_radians)
    
    print(f"Angle: {angle_degrees}°")
    print(f"sin({angle_degrees}) = {sin_value}")
    print(f"cos({angle_degrees}) = {cos_value}")
    print(f"tan({angle_degrees}) = {tan_value}")

angle = float(input("Enter angle in degrees: "))
calculate_trigonometric_values(angle)