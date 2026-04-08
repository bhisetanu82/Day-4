##Handling multiple different kinds of exception with
##single except block

try:
     a=int(input("Enter first integer no:"))
     b=int(input("Enter second integer no:"))
     print(a/b)
except (ValueError, ZeroDivisionError) as message:
     print(message)
