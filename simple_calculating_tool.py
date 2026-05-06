class Calculator:

    def add(self, x, y):
        return x + y

    def subtract(self, x, y):
        return x - y

    def multiply(self, x, y):
        return x * y

    def divide(self, x, y):
        if y == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return x / y

    def run_app(self):
        while True:
            print("\n--- Simple App Calculator ---")
            print("1. Addition\n2. Subtraction\n3. Multiplication\n4. Division")
            
            try:
                choice = input("Choose operation (1/2/3/4): ")
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))
                if choice == '1':
                    print(f"Result: {self.add(num1, num2)}")
                elif choice == '2':
                    print(f"Result: {self.subtract(num1, num2)}")
                elif choice == '3':
                    print(f"Result: {self.multiply(num1, num2)}")
                elif choice == '4':
                    print(f"Result: {self.divide(num1, num2)}")
                else:
                    print("Invalid choice!")

            except ValueError:
                print("Error: Please enter numbers only.")
            except ZeroDivisionError as e:
                print(f"Error: {e}")

            again = input("\nTry again? (yes/no): ").lower().strip()
            if again != 'yes':
                print("Thank you!")
                break

if __name__ == "__main__":
    calc = Calculator()
    calc.run_app()