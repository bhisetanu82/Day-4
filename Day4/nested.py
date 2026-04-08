##Nested try except block


try:
     a=int(input("Enter first number:"))
     b=int(input("Enter second number:"))
     try:
         print(a/b)
     except ZeroDivisionError as msg:
         print(msg)
except ValueError as msg:
     print(msg)
    
    
try:
     a=int(input("Enter first integer no:"))
     b=int(input("Enter second integer no:"))
     print(a/b)
except (ZeroDivisionError, ValueError) as message:
     print(message)
else:
     print("There are no error in try block")
finally:
     print("I am finally block i always executed whether")
