# Q 3( part 1) Program to take heights from customer one by one and convert using list comprehension

# Ask customer for number of customers
n = int(input("Enter number of customers: "))

# input height  by for loop and store in list
L1 = []
for i in range(n):
    h = float(input(f"Enter height of customer {i+1} in inches: "))
    L1.append(h)

# convert in to cm by list comprehension
L2 = [round(v * 2.54, 2) for v in L1]

# print result
print("Heights in inches:", L1)
print("Heights in centimeters:", L2)