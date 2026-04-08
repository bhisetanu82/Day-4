##The concept of default except block, generally we used

try:
     a=int(input("Enter first integer no:"))
     b=int(input("Enter second integer no:"))
     print(a/b)
except (ValueError, ZeroDivisionError) as message:
     print("Enter correct number:",message)
except:
     print("This is default part of except block")

