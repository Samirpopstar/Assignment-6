import csv

def main():
    collect_employee_data()

def collect_employee_data():
    employees = []
    
    print("Employee Data Entry System")
    print("Type 'stop' when you're done entering employee details.\n")
    
    while True:
        try:
            # Get employee name
            name = input("Enter employee name (or 'stop' to finish): ").strip()
            
            if name.lower() == 'stop':
                break
            # Validate name is not empty
            if not name:
                print("Name cannot be empty! Please try again.\n")
                continue
            
            # Get department
            department = input("Enter department: ").strip()
            if not department:
                print("Department cannot be empty! Please try again.\n")
                continue
            
            # Get salary with validation
            while True:
                try:
                    salary = float(input("Enter salary: "))
                    if salary < 0:
                        print("Salary cannot be negative! Please try again.")
                        continue
                    break
                except ValueError:
                    print("Invalid salary! Please enter a valid number.")
            
            # Create employee dictionary
            employee = {
                'Name': name,
                'Department': department,
                'Salary': salary
            }
            
            employees.append(employee)
            print(f"Employee '{name}' added successfully!\n")
        except Exception as e:
            print(f"An error occurred: {e}\n")
            continue
    
    # Write to CSV file if there are employees
    if employees:
        try:
            with open('employees.csv', 'w', newline='') as file:
                fieldnames = ['Name', 'Department', 'Salary']
                
                writer = csv.DictWriter(file, fieldnames=fieldnames)
                
                # Write header
                writer.writeheader()
                
                # Write all employee records
                writer.writerows(employees)
            
            print(f"\n{len(employees)} employee saved to 'employees.csv' successfully!")
        except Exception as e:
            print(f"Error writing to CSV file: {e}")
    else:
        print("\nNo employees were entered.")

main()