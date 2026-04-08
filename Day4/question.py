## A company is transmitting data to another server. The data is in the form of numbers. To secure the data during transmission, they plan to obtain a security key that will be sent along with the data. The security key is identified as the count of the repeating digits in the data.
##
## Write an algorithm to find the security key for the data.
##
## Input:
##
## The input consists of an integer data, representing the data to be transmitted.
##
## Output:
##
## Print an integer representing the security key for the given data. If no data is repeated, it should display -1.
##
## Constraints:
##
## -1
##
##mylist = [5,7,8,3,7,8,9,2,3]
##newlist = []
##
##for i in range(len(mylist)):
##     count = 0
##     key = mylist[i]
##
##     j = i + 1
##     while j < len(mylist):
##         if key == mylist[j]:
##             newlist.append(key)
##         j = j + 1
##
##print(len(newlist))
##





##Find the second largest element

list=[7, 3, 9, 2, 8]
list.sort()
print(list)
print(list[-2])


i=1
while i<=5:
     print(i)
     i=i+1


username=" " #str
password=" " #str
while username !="admin" or password !="admin":
     username=input("Enter username:")
     password=input("Enter password:")

