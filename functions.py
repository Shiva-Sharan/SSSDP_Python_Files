def factorial(n):
     result = 1
     for  i in range(1, n+1):
          result *= i
     return result
if __name__ == '__main__':
     n = int(input('Enter the factorial : '))
     factorial(n)


def ncr(n, r):
     c = factorial(n) / (factorial(r) * factorial(n-r))
     return c
def npr(n, r):
     p = factorial(n) /  factorial(n-r)
     return p

if __name__ == '__main__':
     n = int(input('Enter the total number : '))
     r = int(input('Enter the range : '))
     print(f'{n}c{r} : {ncr(n,r)}')
     print(f'{n}p{r} : {npr(n,r)}')

def  table(number):
	'''
    How  to  print  first  10  rows  of  table 
    '''
	for i in range(1, 10+1):
		print(f'{number} * {i} = {number*i}')
# End  of  the  function
if __name__ == '__main__':
     n = int(input('Enter the table you want : ')) # How  to  read  table  number
     table(n) # How  to  print  the  table