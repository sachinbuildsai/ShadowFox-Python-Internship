# Q1.Write a function that takes two arguments, 145 and 'o', and uses the 'format' function to return a formatted string. Print the result. Try to identify the representation used.
def number_format(number, format_type):
    return format(number, format_type)
   
result = number_format(145,'o') 
print("Formatted number:", result)

#Q2.In a village, there is a circular pond with a radius of 834 meters. Calculate the area of the pond using formula: Circle Area = 
pi = 3.14
radius = 84
area = pi* radius**2
print("Area of pond:", area)
# Bonus: Calculate total water
water_per_square_meter = 1.4
total_water = area * water_per_square_meter 
print("Total water in pond:",int(total_water),"litres")

# Q3. If you cross a 490 meter long street in 7 minutes, calculate your speed in meters per second. Print the answer without any decimal point in it. Hint: Speed = Distance/Time.
distance = 490
time_minutes = 7
time_seconds = time_minutes*60
speed = distance/time_seconds
print("Speed in meters per second:",int(speed))
