# Q 3 (part 2)Program to read heights in inches and convert them to centimeters
# Method : Nested Interactive Loop

#  empty list to store heights in inches
L1 = []

n = int(input("Enter number of customers: "))

# Outer loop to take input from the user
for i in range(n):
    height = float(input(f"Enter height of customer {i+1} in inches: "))
    L1.append(height)

#  empty list to store heights in cm
L2 = []

# Inner loop to convert each height from inches to centimeters
for inch in L1:
    cm = inch * 2.54        # Convert formula
    L2.append(cm)  

# print result
print("Heights in inches:", L1)
print("Heights in centimeters:", L2)
