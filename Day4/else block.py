##We can use else block if no error will generate it is

try:
     a=int(input("Enter first integer no:"))
     b=int(input("Enter second integer no:"))
     print(a/b)
except (ValueError, ZeroDivisionError) as message:
     print("Enter correct number:",message)
else:
     print("Everything is ok")


