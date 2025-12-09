import multiplication_module

def main():
    print_multiplication_table()

def print_multiplication_table():
    print("Multiplication Table Generator")
    
    try:
        n = int(input("Enter the number whose multiplication table you want: "))
        
        limit = int(input("Enter the limit up to which you want the table: "))
        
        if limit <= 0:
            print("Error: Limit must be a positive number!")
            return
        
        table = multiplication_module.multiplication_table(n, limit)
        
        print(f"\nMultiplication Table of {n} up to {limit}:")
        print("-" * 40)
        
        for num, multiplier, result in table:
            print(f"{num} × {multiplier} = {result}")
        
        
    except ValueError:
        print("Error: Please enter valid integer numbers!")
    except Exception as e:
        print(f"An error occurred: {e}")

main()