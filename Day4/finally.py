##Finally block will always executed whether try block
##generate error or not


try:
     a=int(input("Enter first integer no:"))
     b=int(input("Enter second integer no:"))
     print(a/b)
except (ValueError, ZeroDivisionError) as message:
     print("Enter correct number:",message)
finally:
     print("I will always executed")

