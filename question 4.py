"""  
Question 4
"""
class Employee:
    # Class variable to count total number of employees
    count = 0  # This variable is shared by all instances of Employee and its subclasses

    def __init__(self, name, family, salary, department):
        """
        Constructor to initialize an Employee object
        """
        # Instance variables for each employee
        self.name = name
        self.family = family      
        self.salary = salary      
        self.department = department  

        # Increase Employee count whenever a new employee is created
        Employee.count += 1  # Access class variable using class name

    def display(self):
       
        # Prints name, salary, and department
        print(f"Name: {self.name} {self.family}, Salary: {self.salary}, Department: {self.department}")


    def average_salary(employee_list):
        #function to calculate avg salary
        if not employee_list:  # Check if the list is empty
            return 0  # dont division by zero

        # Sum all salaries using a generator expression
        total = sum(emp.salary for emp in employee_list)  
        # Divide total salary by number of employees to get average
        return round(total / len(employee_list), 2)  # Round to 2 decimal places



# FulltimeEmployee Subclass

class FulltimeEmployee(Employee):
    """
    Subclass of Employee
    Inherits all properties and methods from Employee
    Can be extended for full-time specific attributes if needed
    """
    pass  # Currently no extra properties, inherits everything from Employee



# Creating Employee Instances
# Creating Employee objects
e1 = Employee("Ali", "Khan", 50000, "HR")        # Employee 1
e2 = Employee("Sara", "Ahmed", 60000, "Finance") # Employee 2

# Creating FulltimeEmployee objects
f1 = FulltimeEmployee("Usman", "Shah", 70000, "IT")        # Fulltime Employee 1
f2 = FulltimeEmployee("Ayesha", "Ali", 65000, "Marketing") # Fulltime Employee 2

# Store all employees in a list for average salary calculation
all_employees = [e1, e2, f1, f2]  # List of Employee objects (can include subclasses)



# Display Employee Details

print("Employee Details:")
for emp in all_employees:  # Loop through each employee object
    emp.display()          # Call display() method to print employee info


# Display total number of employees
# Access class variable 'count' directly from Employee class
print(f"\nTotal number of employees: {Employee.count}")


# Calculate and display average salary
# Call static method and pass the list of all employees
avg_sal = Employee.average_salary(all_employees)
print(f"Average Salary of all employees: {avg_sal}")
