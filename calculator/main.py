def calculator():
    """
    A simple calculator with basic arithmetic operations
    """
    print("=" * 40)
    print("        USER CALCULATOR")
    print("=" * 40)
    
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        
        print("\nChoose an operation:")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        
        choice = input("Enter your choice (1/2/3/4): ")
        
        if choice == '1':
            result = num1 + num2
            operation = "+"
        elif choice == '2':
            result = num1 - num2
            operation = "-"
        elif choice == '3':
            result = num1 * num2
            operation = "*"
        elif choice == '4':
            if num2 == 0:
                print("\n❌ Error: Division by zero is not allowed!")
                return
            result = num1 / num2
            operation = "/"
        else:
            print("\n❌ Invalid choice! Please select 1, 2, 3, or 4.")
            return
        
        # Display the result
        print("\n" + "=" * 40)
        print(f"📊 Result: {num1} {operation} {num2} = {result}")
        print("=" * 40)
        
    except ValueError:
        print("\n❌ Error: Please enter valid numbers!")
    except Exception as e:
        print(f"\n❌ An error occurred: {e}")

if __name__ == "__main__":
    calculator()