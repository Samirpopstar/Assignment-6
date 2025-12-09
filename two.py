import csv

def main():
    create_student_csv()
    calculate_and_print_averages()

def create_student_csv():
    # Student data
    students = [
        ['name', 'database', 'account', 'java'],
        ['Aadiskar', 80, 60, 55],
        ['Bipin', 50, 80, 90],
        ['Muskan', 90, 28, 63],
        ['Rajesh', 75, 85, 70],
        ['Priya', 88, 92, 85]
    ]
    
    try:
        # Write to CSV file
        with open('students.csv', 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerows(students)
        print("CSV file 'students.csv' created successfully!\n")
    except Exception as e:
        print(f"Error creating CSV file: {e}")

def calculate_and_print_averages():
    try:
        with open('students.csv', 'r') as file:
            reader = csv.DictReader(file)
            
            print("Student Average Scores:")
            print("-" * 40)
            
            for row in reader:
                name = row['name']
                # Get all subject scores and convert to integers
                database_score = int(row['database'])
                account_score = int(row['account'])
                java_score = int(row['java'])
                
                # Calculate average
                average = (database_score + account_score + java_score) / 3
                print(f"{name}'s average score is {average:.2f}")
                
    except FileNotFoundError:
        print("students.csv file not found!")
    except Exception as e:
        print(f"An error occurred: {e}")

main()