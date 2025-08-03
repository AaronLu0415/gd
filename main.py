#!/usr/bin/env python3
"""
Main Python file - Basic examples and demonstrations
"""

def hello_world():
    """Simple hello world function"""
    print("Hello, World!")
    print("Welcome to Python programming!")

def basic_calculator():
    """Simple calculator demonstration"""
    print("\n=== Basic Calculator ===")
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        operation = input("Enter operation (+, -, *, /): ")
        
        if operation == '+':
            result = num1 + num2
        elif operation == '-':
            result = num1 - num2
        elif operation == '*':
            result = num1 * num2
        elif operation == '/':
            if num2 == 0:
                print("Error: Division by zero!")
                return
            result = num1 / num2
        else:
            print("Invalid operation!")
            return
            
        print(f"Result: {num1} {operation} {num2} = {result}")
    except ValueError:
        print("Please enter valid numbers!")

def list_operations():
    """Demonstrate list operations"""
    print("\n=== List Operations ===")
    
    # Create a list
    my_list = [1, 2, 3, 4, 5]
    print(f"Original list: {my_list}")
    
    # Add element
    my_list.append(6)
    print(f"After append: {my_list}")
    
    # Remove element
    my_list.remove(3)
    print(f"After removing 3: {my_list}")
    
    # List comprehension
    squares = [x**2 for x in my_list]
    print(f"Squares of list elements: {squares}")

def dictionary_example():
    """Demonstrate dictionary usage"""
    print("\n=== Dictionary Example ===")
    
    # Create a dictionary
    person = {
        "name": "John Doe",
        "age": 30,
        "city": "New York",
        "skills": ["Python", "JavaScript", "SQL"]
    }
    
    print(f"Person info: {person}")
    print(f"Name: {person['name']}")
    print(f"Skills: {person['skills']}")
    
    # Add new key-value pair
    person["email"] = "john@example.com"
    print(f"After adding email: {person}")

def main():
    """Main function to run all examples"""
    print("=== Python Examples ===")
    
    # Run all examples
    hello_world()
    basic_calculator()
    list_operations()
    dictionary_example()
    
    print("\n=== Program Complete ===")

if __name__ == "__main__":
    main() 