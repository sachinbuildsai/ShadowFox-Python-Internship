#  Q1.Create a variable named pi and store the value 22/7 in it. Now check the data type of this variable.
pi = 22/7
print("value of pi:",pi) 
print("Data type:",type(pi))

#Q2.Create a variable called for and assign it a value 4. See what happens and find out the reason behind the behavior that you see.
# for = 4 
# print(for)
#SyntaxError: invalid syntax

for_number = 4 
print(for_number)

#Q3.Store the principal amount, rate of interest, and time in different variables and then calculate the simple interest for 3 years. Formula:Simple Interest = P*R**T/100.
P = 10000
R = 5
T = 3
SI = (P*R*T)/100
print("Principal:",P)
print("Rate:",R)
print("Time:",T)
print("Simple Interest:",SI)