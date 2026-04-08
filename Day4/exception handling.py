##Exception Handling

n1=int(input("Enter first value:"))
n2=int(input("Enter second value:"))
try:
     print(n1/n2)
except:
     print("can't divide by zero")
     print("to be continue")



try:
     n1=int(input("Enter first value:"))
     n2=int(input("Enter second value:"))
     print(n1/n2)
except ZeroDivisionError:
     print("can't divide by zero")
except ValueError:
     print("Enter only integer value:")
    
print("to be continue")
