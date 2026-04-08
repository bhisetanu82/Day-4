






##    
##    
## 
##
##
##
## name ='programming'
## vowels =['a','e','i','o','u']
## cons=0
## vowel=0
## for i in name:
##     if i in vowels:
##         vowel +=1
##     else:
##         cons+=1
## print("consonants= ",cons)
## print("vowels= ",vowel)
##
##
##Remove all occurrences of an Element in a List:
##
##Question- Write a function to remove all occurrences of a specific element from a list
##Logic- Use list comprehensions or a loop to filter out the element
##Sample Input- List [1,2,2,3,4,2] and Element 2
##Expected Output- List [1,3,4]
##
##
## def remove_element(lst, element):
##     new_list = []
##    
##     for item in lst:
##         if item != element:
##             new_list.append(item)
##    
##     return new_list
##
## my_list = [1, 2, 2, 3, 4, 2]
## element = 2
##
## result = remove_element(my_list, element)
##
## print(result)
##
##
##
##Calculate the Product of List Elements:
##
##Question- Write a function to calculate the product of all elements in a list
##Logic- Use a loop to iterate through the list and accumulate the product
##Sample Input- [2,3,4,5]
##Expected Output- 120
##
## def calculate_product(lst):
##     product = 1
##    
##     for item in lst:
##         product = product * item
##    
##     return product
##
## my_list = [2, 3, 4, 5]
##
## result = calculate_product(my_list)
##
## print(result)
##
