'''Function  programs
----------------------
1) Write  a  function  to  determine  sum  of  the  digits  of  the  number  repeatedly  until  single  digit  number  is  obtained
     Input :  199
     Output :  1  becoz  sod(199) = 19 , sod(19) = 10 , sod(10) = 1 --> 199 = 1+9+9=19 ---> 19 = 1+9=10 ---> 10=1+0=1
     Output  of  each  function  call  to  sod()  is  input  to  next  function  call  of  sod()
     Hint:  Reuse  sod()  function  defined  in  earlier  programs  but  do  not  rewrite
'''
def sod(number):
    string = str(number)
    sum = 0
    while len(string) > 1:
        for i in string:
            sum += int(i)
        string = str(sum)
        if sum > 9:
            sum = 0
    return sum

number = int(input('Enter any number : '))
sod(number)

'''
2) Write  a  function  to  reverse  a  number  and  also  write  a  function  to  test  whether  it  is  palindrome  or  not
     (A  number  is  called  palindrome  when  input  number  and  reverse  number  are  same)
     Input : 678
     Reverse  number : 876
     Not  palindrome  becoz  678  and  876  

      Input : 121 
      Reverse  number : 121
      Palindrome
'''
n = input('Enter anything :')
if n == n[::-1]:
    print(f'Reverse number : {n[::-1]}')
    print('Palindrome')
else:
    print(f'Reverse number : {n[::-1]}')
    print(f'Not  palindrome  becoz  {n} and {n[::-1]}')

'''
3) Write  a  function  to  test  a  number  is  perfect  or  not
    (A  number  is  called  perfect  when  sum  of  divisors  is  same  as  input  number)
     Input : 6
    Output : Perfect  number  becoz  1 + 2 + 3 = 6
    
    Input : 14
    Output : Not  a  perfect  number  becoz  1 + 2 + 7 = 10  but  not  14
    
    Input : 28
    Output : Perfect  number  becoz   1 + 2 + 4 + 7 + 14 = 28
'''
def perfect_num(n):
    sum = 0
    for i in range(1, (n//2)+1):
        if n % i == 0:
            sum += i
    if sum == n:
        return f'Perfect number'
    return f'Not a perfect number'

n = int(input('Enter the number :'))
perfect_num(n)

'''
4) Write  a  program  to  print  all  perfect  numbers  between  1  and  n  and  how  many  are  they ?
     Import  perfect()  function  defined  in   previous  program  but  do  not  rewrite 
'''
from perfect import perfect_num
def print_perfect_num(n):
     for i in range(n+1):
          if perfect_num(i) == 'Perfect number':
               print(i)

n = int(input('Enter number : '))
print_perfect_num(n)

'''
5) Write  a  function  to  test  a  number  is  armstrong  number  or  not
     Input : 153
     Output :  Armstring  becoz  1 ^ 3 + 5 ^ 3 + 3 ^ 3 = 153
     
     Input :  1234
     Output :  Not  armstring  becoz   1 ^ 4 + 2 ^ 4 +  3 ^ 4 + 4 ^ 4 = 1 + 16 + 81 + 256 = 354
'''
def armstrong(n):
     s = str(n)
     sum = 0
     for i in s:
          sum += int(i) ** int(s[-1])
     if sum == n:
          return f'Armstrong number'
     return f'Not Armstrong number'

if __name__ == '__main__':
     n = int(input('Enter any number : '))
     armstrong(n)

'''
6) Write  a  program  to  print  all  armstrong  numbers  between  1  and  1000  and  how  many  are  they ?
     Import  armstrong()  function  defined  in   previous  program  but  do  not  rewrite 
'''
from armstrong import armstrong
def arm_num(n):
     for i in range(1, n+1):
          if armstrong(i) == 'Armstrong number':
               print(i)

n = int(input('Enter any number : '))
arm_num(n)

'''
7) Write  a  function  to  test  a  number  is  perfect  square  or  not
     Input :  36
     Output : Perfect  square  becoz  6 ^ 2 = 36
     
     Input :   35
     Output : Not  a  perfect  square 
     Hint:  Take  sqrt  and  square  the  result
'''
def sqrt(n):
     for i in range(2, (n//2)+1):
        if i * i == n:
          return 'Perfect Square'
     return 'Not a perfect sqaure'

if __name__ == '__main__':
   n = int(input('Enter any number : '))
   sqrt(n)

'''
8) Write  functions  for  Gcd(or  Hcf)  and  Lcm  of  2  numbers
     Inputs : 12  and   15
     Gcd : 3
     Lcm : (12 * 15) / 3 = 60
     
     Inputs : 4  and  7
     Gcd : 1
     Lcm : (4 * 7) / 1 = 28
    
     Inputs :  0  and  7
     Gcd : 7
     Lcm : (0 * 7) / 7 = 0

    Lcm  formula :  Product  of  the  two  numbers / gcd
'''

def gcd_lcm(n, n1):
    count = max(n, n1)
    count1 = min(n, n1)
    remainder = 0
    while count != 0:
        if count % count1 != 0:
            remainder = count % count1
            count = count1
            count1 = remainder
        elif count % count1 == 0:
            print(f'Gcd : {remainder}\nLcm : {(n*n1)/remainder:.0f}')
            break

if __name__ == '__main__':
   a = int(input('Enter 1st number : '))
   b = int(input('Enter 2nd number : '))
   gcd_lcm(a, b)

'''
9) Write  a  function  for  n!
     Formula  for  n!  :  1 * 2 * 3 *  ....  * n
     Input : 5
     Output : 120
'''
def factorial(n):
     result = 1
     for  i in range(1, n+1):
          result *= i
     return result
if __name__ == '__main__':
     n = int(input('Enter the factorial : '))
     factorial(n)

'''
10) Write  a  program  to  print  0! , 1! , 2! ,....... n!
      Hint:  Import  fact()  function  defined  in  previous  program  but  do  not  rewrite
      Input : 5
      Outputs :  0! = 1
                       1! = 1
                       2! = 2
                       3! = 6
                       4! = 24
                       5! = 120
'''
from factorial import factorial
n = int(input('Enter number of factorials: '))
for i in range(n+1):
    print(f'{i}! = {factorial(i)}')

'''
11) Write  functions  for  ncr  and  npr
     ncr  formula : n! / (r! * (n - r)!)
     npr  formula : n! / (n - r)!
     Hint:  Import  factorial()  function  defined  in  math  module
     Inputs :   5  and  2
     Outputs :  5 c 2 : 10
                      5 p 2 : 20
'''
def ncr(n, r):
     c = factorial(n) / (factorial(r) * factorial(n-r))
     print(f'{n}c{r} : {c:.0f}')
     return c
def npr(n, r):
     p = factorial(n) /  factorial(n-r)
     print(f'{n}p{r} : {p:.0f}')
     return p

if __name__ == '__main__':
     n = int(input('Enter the total number : '))
     r = int(input('Enter the range : '))

'''
12) Write  a  function  to  print  pascal's  triangle 
      
      Input : 4
      Output :       0c0
                    1c0         1c1
               2c0      2c1        2c2
           3c0    3c1      3c2        3c3
      Hint:  Import  ncr()  function  defined  in  previous  program  but  do  not  rewrite
'''
n = int(input('Enter the number of lines : '))
for i in range(n):
      print(' ' * (n-1-i), end = '')
      for j in range(i+1):
            print(f'{i}c{j}', end = ' ')
      print()

'''
13) Write  a  function  for  sin  x
      sin  x   formula  :  x  -  x ^ 3 / 3!  +  x ^ 5 / 5!   -   x ^ 7 / 7!   + - ......
      
      Input : 30  degrees
      Output :  sin(30) = 0.5
'''
def sin(x):
     r = x * (3.141592653589793/180)
     rg = int(r*10)
     sin = 0
     for n in range(rg // 2 + 1):
          a = (2 * n) + 1
          result = (((-1) ** n) * (r ** a)) / factorial(a)
          sin += result
     print(f'{sin:.4f}')

if __name__ == '__main__':
     x = int(input('Enter the degrees : '))
     sin(x)

'''
14) Write  a  function  for  cos  x
      cos  x  formula :  1  -  x ^ 2 / 2! + x ^ 4 / 4! - x ^ 6 / 6! +- ......
      
      Input : 60  degrees
      Output :  cos(60) = 0.5
'''
def cos(x):
     r = x * (3.141592653589793/180)
     rg = int(r*10)
     cos = 0
     for n in range(rg // 2 + 1):
          a = (2 * n) 
          result = (((-1) ** n) * (r ** a)) / factorial(a)
          cos += result
     print(f'{cos:.4f}')

if __name__ == '__main__':
     x = int(input('Enter the degrees : '))
     cos(x)

'''
15) Write  a  function  for  e ^  x 
      e ^ x  formula : 1  + x + x ^ 2 / 2! + x ^ 3 / 3! + ......

      Input :  1
      Outut :  2.71828
'''
def exponent(x):
     r = x * (3.141592653589793/180)
     rg = int(r*10)
     expo = 0
     for n in range(rg // 2 + 1):
          result = (r ** n) / factorial(n)
          expo += result
     print(f'{expo:.4f}')

if __name__ == '__main__':
     x = int(input('Enter the degrees : '))
     exponent(x)

'''
16) Write  a  function  to  evaluate   1 - 1 / 2 + 1 / 4 - 1 / 6 + 1 / 8 - +  ......  'n'  terms
      Input  :  5  (Add  5  terms)
      Output :  Sum  of  first  5  terms
'''
def sum_of_terms(x):
      sum = 1
      for i in range(1, x+1):
            a = (2 * i)
            result = ((-1)**i)/(a)
            sum += result
      print(sum)

      
if __name__ == '__main__':
     x = int(input('Enter the number : '))
     sum_of_terms(x)

'''
17) Write  a  function  to  convert  decimal  number  to  binary  number
      Input :  25
      Output :  11001
'''
def decimal_to_bin(x):
      remainder = 0
      binary = ''
      while x != 0:
            if x / 2 != 0:
                  remainder = x % 2
                  x = x // 2
                  binary += str(remainder)
      return binary[::-1]

     
if __name__ == '__main__':
     x = int(input('Enter the number seperated by space : '))
     print(decimal_to_bin(x))

'''
18) Write  a  function  to  convert  binary  number  to  decimal  number
       Input :  110101
       Output :  53

       Input :  12010
       Output : Invlaid  binary  number (due  to  2)
'''
def bin_to_decimal(x):
       a = str(x)
       sum = 0 
       for i in range(len(a)-1, -1, -1):
           if int(a[i]) < 2:
              sum += 2 ** (len(a)-(i+1)) * int(a[i])  
           else:
              print('Invalid binary number (due to ', a[i], ')', sep='')
              return ''
       return f'Output : {sum}'
              

if __name__ == '__main__':
     x = int(input('Enter the number seperated by space : '))
     print(bin_to_decimal(x))

'''
19) Write  a  function  for  a ^ b  without  using  pow()  function  and  **  operator
       Inputs :  4.5  and  3
       Outputs :  Result  of  4.5 ^ 3

       Inputs :  4.5  and  -3
       Outputs :  Result  of  4.5 ^ -3
    
       Inputs :  4.5  and  0
       Outputs : 1
'''
def pow(x, r):
       result = 1
       if r > 0:
              for i in range(r):
                     result *= x
              print(result)
       elif r < 0:
              for i in range(-(r)):
                     result *= x
              result = 1/result
              print(result)      
       
if __name__ == '__main__':
     x = float(input('Enter the number : '))
     r = int(input('Enter the power : '))
     pow(x, r)


'''
20) Write  a  function  to  return  absolute  value  of  a  number  without  using  abs()  and   fabs()
       Input : -25
       Output :  25
       
       Input :  72
       Output :  72
'''
def abs(x):
       if x > 0:
             return x
       else:
             return -(x)
       
if __name__ == '__main__':
     x = float(input('Enter the number : '))
     print(abs(x))

'''
21) Write  a  function  to  return  largest  of  two  numbers.
       Use  the  function  to  determine  largest  of  three  numbers
       Input :  10 , 20 , 15
       Output :  20
'''
def max(x):
       max = 0
       for i in x:
              a = int(i)
              if type(a) == int:
                     if max < float(i):
                            max = float(i)
              else: 
                     print('Input should be float or Interger')
       return max

if __name__ == '__main__':
     x = input('Enter the number seperated by space : ').split()
     print(max(x))

'''
22) Write  a  functon  to  return  square  root  of  a  number  without  using  sqrt()  , pow()  and  **  operator
       Input : 6.25
       Ouput : 2.5
'''
def sqrt(x):
     pass
          

if __name__ == '__main__':
     x = int(input('Enter the number seperated by space : '))
     print(sqrt(x))

'''
Write  a  program  to  print  number  in  words
 
Let  input  be  123456789
What  is  the  output ?  --->  Tweleve  crores  thirty  four  lakhs  fifty  six  thousand  seven  hundred  eighty  nine
 
1) a = ['' , 'One' , 'Two' , 'Three' , 'Four' , 'Five' , 'Six' , 'Seven' , 'Eight' , 'Nine' , 'Ten' ,   'Eleven' , 'Twelve' ,
           'Thirteen' , 'Fourteen' , 'Fifteen' , 'Sixteen' , 'Seventeen' ,  'Eightteen' , 'Nineteen']
 
2) b = [''  , '' , 'Twenty' , 'Thirty' , 'Forty' , 'Fifty' , 'Sixty' , 'Seventy' , 'Eighty' , 'Ninety']
            0     1          2              3            4             5           6              7               8               9

3) s = ''
 
4) How  to  concatenate  92  in  words  to  global  variabe  's' ?  ---> b[92 // 10]  and  a[92 % 10]  = b[9]  and  a[2]
    How  to  concatenate  50  in  words  to  global  variabe  's' ?  --->  b[50 // 10]  and  a[50 % 10]  = b[5]  and  a[0]
 
5) How  to  concatenate  14  in  words  to  global  variabe  's' ?  --->  a[14]
    How  to  concatenate  4  in  words  to  global  variabe  's' ?  ---> a[4]
 
6) How  to  obtain  crores  part  of  123456789 ?  --->  123456789 // 10000000 = 12
    How  to  obtain  lakhs  part  of  123456789 ?  --->  123456789 // 100000 % 100 = 1234 % 100 = 34
    How  to  obtain  thousands  part  of  123456789 ?  --->  123456789 // 1000 % 100 = 123456 % 100 = 56
    How  to  obtain  hundreds  part  of  123456789 ?  --->  123456789 // 100 % 10  = 1234567 % 10 = 7
    How  to  obtain  last  two  digits  of  the  number ?  ---> 123456789 % 100 = 89
'''
s = '' 
def  words(n , units):	
	''' 
	How  to  concatenate  'n'  in  words  to  global  variable  's'
	How  to  concatenate  units  to  global  variable  's'
    '''
	global s
	s += b[n // 10] + " " + a[n % 10] + " "
	s += units + ' '
    
'''
1) words(92 , 'Crores')  
    What  is  concatenated  to  global  variable  's' ? ---> 	 
 
2) words(50 ,  'Lakhs')  
    What  is  concatenated  to  global  variable  's' ? --->
 
3) words(14 , 'Thousand')
    What  is  concatenated  to  global  variable  's' ? --->  
 
4) words(7 , 'Hundred') 
    What  is  concatenated  to  global  variable  's' ? --->  

5) words(0 , 'Crores')   
    What  is  concatenated  to  global  variable  's' ? --->  
'''
a = ['' , 'One' , 'Two' , 'Three' , 'Four' , 'Five' , 'Six' , 'Seven' , 'Eight' , 'Nine' , 'Ten' , 'Eleven' , 'Twelve' , 
       'Thirteen' , 'Fourteen' , 'Fifteen' , 'Sixteen' , 'Seventeen' , 'Eightteen' , 'Nineteen']
b = ['' , '' , 'Twenty' , 'Thirty' , 'Forty' , 'Fifty' , 'Sixty' , 'Seventy' , 'Eighty' , 'Ninety']
n = int(input('Enter any number (max : 999999999)  : '))  
#    0    1         2              3            4             5            6                7            8               9
words(n // 10000000, "crores")  # How  to  call  words()  function  with  crores  part
words(n // 100000 % 100, "lakhs") # How  to  call  words()  function  with  lakhs  part
words(n // 1000 % 100, "thousands") # How  to  call  words()  function  with  thousands  part
words(n // 100 % 10, "hundred") # How  to  call  words()  function  with  hundred  part
words(n % 100, "") # How  to  call  words()  function  with  last  two   digits
print(s) # print(How  to  print  the  result)

'''
Write  a  function  to  determine  sum  of  digits  of  the  number

What  is  the  sum  of  digits  for  9247 ?  --->  22
'''
def  sod(n):
	string = str(n)
	sum = 0
	for i in string:
		sum += int(i)
	return sum
# End  of  the  function
n = int(input('Enter the number : ')) # How  to  read  a  number
a = sod(n) # How  to  obtain  sum  of  the  digits
print(a) # How  to  print  the  result

'''
Write  a  function  to  test  a  string  is  palindrome  (or)  not

What  is  a  palindrome  string  ?  ---> Input  string  and  reverse  string  should  be  the  same
'''
def  palin(x):
	if x == x[::-1]:
		return True
	return False
'''	
1) palin('rama')  --->  false

2) palin('madam')  --->  true
'''
x = input('Enter the string : ') # How  to  read  string  
a = palin(x) # How  to  call  palin()  function
print(a) # How  to  print  palindrome  (or)  not  palindrome  message

# Write  a  function  for  string  length  without  using  len()  function
def  length(x):
	'''
	How  to  return  string  length  without  len()  function
	'''
	count = 0
	for i in x:
		count += 1
	return count
# length('Hyd')  --->
x = input("enter a string : ") # How  to  read  string
print(length(x)) # How  to  print  string  length

'''
Write  a  program  to  print  characters  at  even  and  odd  indexes  without  slice

							 0      1      2      3     4     5     6      7
Let  input  be        R      a     m      a             R     a      o

odd =  '' + 'a' + 'a' + 'R' + 'o' 
even = ''  + 'R' + 'm' + ' ' + 'a'
'''
def  even_odd(x):	
	'''
	How  to  return  two  objects  even  and  odd
	'''
	odd = ''
	even = ''
	for i in range(len(x)):
		if i % 2 == 0:
			even += x[i]
		else:
			odd += x[i]
	print(odd)
	print(even)
	return ''
# End  of  the  function	
x = input('Enter the string : ') # How  to  read  a  string
a = even_odd(x) # How  to  call  even_odd()  function
print(a) # How  to  print  the  results

'''
Input :    A   4   B   3   C   2   $   5
               0   1    2   3   4   5   6   7

Output :  AAAABBBCC$$$$$

1) What  is  the  result  of  'A' * 4  ?  ---> 'AAAA'

2)  i        a[i]       a[i + 1]          out
   -------------------------------------------------------
                                               ''
    0        'A'         '4'			   '' + 'A' * 4 = 'AAAA'								   
    
	2        'B'         '3'			   'AAAA' + 'B' * 3 = 'AAAABBB'								   
	
	4        'C'         '2'			   'AAAABBB' + 'C' * 2 = 'AAAABBBCC'
	
	6        '$'         '5'			   'AAAABBBCC' + '$' * 5 = 'AAAABBBCC$$$$$'
   -------------------------------------------------------
What  is  the  difference  between  a[i]   and  a[i + 1] ?  --->  a[i]  is  ith  char  of  string 
																										and 
																								a[i + 1]  is  (i + 1)th  char  of  string
'''
def  repeat(x):
    '''
	return  the  result  or  message
    '''
    char = x[::2]
    digits = x[1::2]
    result = ''
    for i in range(len(char)):
        result += char[i] * int(digits[i])
    return result
# End  of  the  function	
x = input('Enter the string with alternate character and digit : ') # How  to  read  a  string  with  alternate  character  and  digit 
a = repeat(x) # How  to  call  repeat()  function
print(a) # How  to  print  the  result

'''
Write  a  function  to  remove  duplicate  characters  of  the  string  without  using  set

1) Let  input  be   RAMA  RAO
    What  is  the  output ? --->  RAM<space>O

2) out = ''  + 'R' = 'R' + 'A' = 'RA' + 'M' = 'RAM' + ' ' = 'RAM ' + 'O' = 'RAM O'

3) What  should  be  done  if  the  character  is  not  in  out  object ?  ---> Concatenate  the  character  to  out  object

4) What  should  be  done  if  the  character  is  already  in  out  object ?  ---> 	Ignore  the  character

5) Hint:  Use  not  in   operator
'''
def  remove(x):
		'''
		How  to  return  string  without  duplicate  characters
		'''
		result = ''
		for i in x:
			if i not in result:
				result += i
		return result 
# End  of  the  function	
x = input('Enter a string : ') # How  to  read   a  string
a = remove(x) # How  to  call  remove()  function
print(a) # How  to  print  the  result

''''
Write  three  functions:
a) first_element() :  Return  first  element  of  the  list  and  None  if  list  is  empty

b) last_element() :  Return  last  element  of  the  list  and  None  if  list  is  empty

c) middle_list() :  Return  list  of  all  elements  except  first  and  last  elements,  
						    return  None  if  list  is  empty   and  
							return  empty  list  if  list  has  two  elements
'''
def  first_element(list):
	'''
	How  to  return  first  element  of  the  list  and  None  if  list  is  empty
	'''
	if list == []:
		return None
	return list[0]

def  last_element(list):
	'''
	How  to  return  last  element  of  the  list  and  None  if  list  is  empty
	'''
	if list == []:
			return None
	return list[-1]	
	
def  middle_list(list):
	'''
	How  to  return  list  of  all  the  elements  except  first  and  last  elements , 
	return  None  if  list  is  empty  and 
	return  empty  list  if  list  has  two  elements
	'''
	result = []
	if list == []:
		return None
	elif len(list) == 2:
		return []
	else:
		for i in range(1,len(list)-1):
			result.append(list[i])
		return result
# End  of  the  function
list = input('Enter the elements seperated by space : ').split() # How  to  read  list
a = first_element(list) # How  to  call  first_element()  function
b = last_element(list) # How  to  call  last_element()  function
c = middle_list(list) # How  to  call  middle_element()  function
print(a, b, c, sep='\n') # How  to  print  the  results

# Write  a  function  which  returns  True  if  list  has   duplicate  elements  and  False  if  all  the  elements  are  unique
def  has_duplicates(list):
    '''
    return  True  if  list  has   duplicate  elements  and  False  if  all  the  elements  are  unique
    '''
    new_list = []
    for i in list:
        if i in new_list:
            return True
        else:
            new_list.append(i)
    return False
# End  of  the  function
list = input('Enter the elements seperated by space : ').split() # How  to  read  list
a = has_duplicates(list)  # How  to  call  has_duplicates()  function
print(a) # How  to  print  the  result  i.e. True / False

'''
Write  a  program  to  print  each  digit  of  the  number  in  words

Let  input  be  9247
What  is  the  output ?  ---> Nine  Two  Four  Seven
'''
def  words(number):
	'''
	How  to  return  each  digit  of  number  in  words
	'''
	list = ['Zero', 'One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine']
	string = str(number)
	result = ''
	for i in string:
		result += list[int(i)] + ' '
	return result
# End  of  the  function	
n = int(input('Enter a number :')) # How  to  read  number
a = words(n) # How  to  call  words()  function
print(a) # How  to  print  the  result

'''
Write  a  function  to  print  mathematical  table  of  a  number

Let  input  be  7,
What  is  the  output ?  --->  7 * 1 = 7
                       						 7 * 2 = 14
			  								 7 * 3 = 21
												 .....
											 7 * 10 = 70
'''
def  table(number):
	'''
    How  to  print  first  10  rows  of  table 
    '''
	for i in range(1, 10+1):
		print(f'{number} * {i} = {number*i}')
	return ''
# End  of  the  function
n = int(input('Enter the table you want : ')) # How  to  read  table  number
print(table(n)) # How  to  print  the  table