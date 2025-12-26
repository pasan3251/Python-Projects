try:
    # Code that might raise an exception
    x = int(input("Enter a number: "))
    result = 10 / x
except ZeroDivisionError:
    # Handles division by zero
    print("You cannot divide by zero!")
except ValueError:
    # Handles invalid input (e.g., not a number)
    print("That's not a valid number!")
else:
    # Runs if no exception occurred
    print(f"Result is {result}")
finally:
    # Always runs, regardless of exceptions
    print("Execution completed.")

# try:
#     x = int(input("Enter a number: "))
#     print(10 / x)
# except Exception as e:
#     print(f"An error occurred: {e}")
