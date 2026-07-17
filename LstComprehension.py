'''sqr = []
for i in range(1,11):     #normal method
    sqr.append(i ** 2)
print(sqr) '''
  
#comprehension method

'''sqr = [i ** 2 for i in range(1,11)]
print(sqr)'''

#-----------even no. sqr---------
sqr = [i ** 2 for i in range(1,11) if i%2==0]
print(sqr)