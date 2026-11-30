#Q1 : BMI Calculator
height = float(input("Enter height in meters:"))
weight = float(input("Enter weight in kg:"))
if height <= 0 or weight <=0:
    print("Please enter valid height and weight.")
else:
 BMI = weight/(height**2)
print("Your BMI is:",round(BMI,2))
if BMI >= 30:
    print("Category:Overweight")
elif BMI >= 18.5:
 print("Category: Normal")
else:
 print("Category: Under weight")
 
 #Q2 : Find Country of a City
Australia = ["Sydney","Melbourne","Brisbane","Perth"]
Uae = ["Dubai","Abu Dhabi","Sharjah","Ajman"]
India = ["Mumbai","Banglore","Chennai","Delhi"]
City = input("Enter a city name: ").strip().title()
if City in Australia:
     print(City,"is in Australia")
elif City in Uae:
     print(City, "is in Uae")
elif City in India:
     print(City,"is in India")
else:
     print("City not found in the given list.")

# Q3 : Check Same Country
Countries ={
     "Australia": ["Sydney","Melbourne","Brisbane","Perth"],
     "Uae": ["Dubai","Abu Dhabi","Sharjah","Ajman"],
     "India": ["Mumbai","Banglore","Chennai","Delhi"]
 }
City1 = input("Enter the First City:").strip().title()
City2 = input("Enter the Second City:").strip().title()
Country1 = None
Country2 = None
for Country, Cities in Countries.items():
    if City1 in Cities in Countries.items():
        if City1 in Cities:
            Country1 = Country
for Country, Cities in Countries.items():
  if City2 in Cities:
    country2 = Country
if Country1 is None or Country2 is None:
    print("One or both Cities are not in the given list.")
elif Country1 == Country2:
    print("Both Cities are in", Country1)
else:
    print("They don't belong to the same country.") 