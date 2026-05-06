class Calculator:
    
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return a / b

class CalculatorApp:
    
    def __init__(self):
        self.calc = Calculator()

    def run(self):
        while True:
            print("\n--- Simple App Calculator ---")
            print("Select Operation:\n1. Addition\n2. Subtraction\n3. Multiplication\n4. Division")
            
            try:
                choice = input("Enter choice (1/2/3/4): ")
                if choice not in ['1', '2', '3', '4']:
                    print("Error: Invalid selection.")
                    continue

                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))

                if choice == '1':
                    print(f"Result: {self.calc.add(num1, num2)}")
                elif choice == '2':
                    print(f"Result: {self.calc.subtract(num1, num2)}")
                elif choice == '3':
                    print(f"Result: {self.calc.multiply(num1, num2)}")
                elif choice == '4':
                    print(f"Result: {self.calc.divide(num1, num2)}")

            except ValueError:
                print("Error: Please enter a valid number.")
            except ZeroDivisionError as e:
                print(f"Error: {e}")

            again = input("\nDo you want to try again? (y/n): ").lower().strip()
            if again != 'y':
                print("Thank you!")
                break

if __name__ == "__main__":
    app = CalculatorApp()
    app.run()