'''
Write  a  function  to  return  distinct  vowels  of  the  string  without  using  set

1) Let  input  be   RaMA  rAo
    What  is  the  output ?  ---> AO

2) Same  as   prog12a  with  minor  changes

3) What  does  'hyd' . upper()  do ? ---> Returns  'HYD'
'''
def   distinct_vowels(a):
	'''
	How  to  return  string  with  distinct  vowels
	'''
	result = ''
	for i in a:
		if (i not in result) and (i in 'AEIOU'):
			result += i
	return result
# End  of  the  function	
string = input('Enter the string : ').upper() # How  to  read  mixed  case  string  
b = distinct_vowels(string) # How  to  call  distinct_vowels()  function
print(b) # How  to  print  the  result

# Write  a  function  which  returns  True  if  list  has   duplicate  elements  and  False  if  all  the  elements  are  unique
def  has_duplicates(n):
    '''
    return  True  if  list  has   duplicate  elements  and  False  if  all  the  elements  are  unique
    '''
    return len(n) == len(set(n))
# End  of  the  function
list = input('Enter the elements seperated by space : ').split() # How  to  read  list
b = has_duplicates(list) # How  to  call  has_duplicates()  function
print(b) # How  to  print  the  result  i.e. True / False

'''
Write  a  program  to  print  tables  1 , 2 , 3 .... n   pagewise

1) What  is  to  be  printed  in  general ?  --->  Table  'i'  where  'i'  varies  from  1  to  n

2) Import   table()  function  defined  in  prog16a   but  do  not  rewrite

3) Do  not  print  all  the  tables  simultaneously
    i.e.  print  tables  one  at  a  time
'''	
import os
n = int(input('Enter the number of you want : ')) # How  to  read  value  of  'n'
# How  to  print  tables  1  to  'n'   one  at  a  time  but  not  all  simitaneously
for i in range(1, n+1):
    table(i)
    os.system('pause')
    os.system('cls')

# Find outputs  (Home  work)
print( 'green'   in   'Hyd  is  green  city') # True
print('day'   in   'Sankar  dayal  sarma') # True
print('Green'   in   'Hyd  is  green  city') # False
print('d  is'   in   'Hyd  is  green  city')  # True
print('dis'   in   'Hyd  is  green  city')  # False
print('iniv'   in   'Srinivas')   # True
print('iniv'   not   in   'Srinivas') # False

'''  (Home  work)
Slice  demo  program
0      1       2        3      4       5       6       7
R      a      m        a               R       a       o
-8    -7     -6      -5     -4      -3     -2      -1
'''
a = 'Rama Rao'
print(a [ : 7 : 2]) #  a[0 : 7 : 2]  --->  string  from  indexes  0  to  6  in  steps  of  2  i.e.  Rm a
print(a [ : 7]) #  a[0 : 8 : 2]  --->  string  from  indexes  0  to  6  in  steps  of  1  i.e.  Rama ra
print(a [2 : 4]) #  a[2 : 4 : 1]  --->  string  from  indexes  2  to  3  in  steps  of  1  i.e.  ma
print(a [2 : ]) #  a[2 : 8 : 1]  --->  string  from  indexes  2  to  7  in  steps  of  1  i.e.  ma Rao
print(a [ : 4 ]) #  a[0 : 4 : 1]  --->  string  from  indexes  0  to  3  in  steps  of  1  i.e.  Rama
print(a [ : : 2])  #  a[0 : 8 : 2]  --->  string  from  indexes  0  to  7  in  steps  of  2  i.e.  Rm<space>a
print(a [-6 : -1]) #  a[-6 : -1 : 1]  --->  string  from  indexes  -6  to  -2  in  steps  of 1  i.e.  ma Ra
print(a [-6 : ]) #  a[-6 : 8 : 1]  --->  string  from  indexes  -6  to  7  in  steps  of  1  i.e.  ma Rao
print(a [: -4 : -1]) #  a[-1 : -4 : -1]  --->  string  from  indexes  -1  to  -3  in  steps  of  -1  i.e. oaR
print(a [-3 : -1]) #  a[-3 : -1 : 1]  --->  string  from  indexes  -3  to  -2  in  steps  of  -1  i.e.  R
print(a [-3 : ]) #  a[-3 : 8 : 1]  --->  string  from  indexes  -3  to  7  in  steps  of  1  i.e.  Rao
print(a [ : : ]) #  a[0 : 8 : 1]  --->  string  from  indexes  0  to  7  in  steps  of  1  i.e.  Rama Rao
print(a [ : ]) #  a[0 : 8 : 1]  --->  string  from  indexes  0  to  7  in  steps  of  1  i.e.  Rama Rao
print(a [ : : -1]) #  a[-1 : -9 : -1]  --->  string  from  indexes  -1  to  -8 in  steps  of  -1  i.e.  aor amaR
print(a [ : : -2])  #  a[-1 : -9 : -2]  --->  string  from  indexes  -1   to  -8  in  steps  of   -2  i.e. oRaa
print(a [ -2 : : -2]) #  a[-2 : -9 : -2]  --->  string  from  indexes  -2  to  -8  in  steps  of  -2  i.e. a mR
print(a [2 : 8]) #  a[2 : 8 : 1]  --->  string  from  indexes  2  to  7  in  steps  of  1  i.e.  ma Rao
print(a [2 : 8 : -1]) #  a[2 : 8 : -1]  ---> []
print(a [ : -6 : -1]) #  a[-1 : -6 : -1]  --->  string  from  indexes  -1  to  -5  in  steps  of  -1  i.e. oaR a
print(a [2 : -3]) #  a[2 : -3 : 1]  --->  string  from  indexes  2  to  -4  in  steps  of  1  i.e.  ma
print(a [1 : 6 : 2]) #  a[1 : 6 : 2]  --->  string  from  indexes  1  to  5  in  steps  of  2  i.e.  aaR
print(a [ : -5 : -5]) #  a[-1 : -4 : -5]  --->  string  from  indexes  -1  to  -5  in  steps  of  -5  i.e.  ''
print(a [2 : -5]) #  a[2 : -5 : 1]  --->  string  from  indexes  2  to  -6  in  steps  of  1  i.e.  ''
print(a [2 : -5 : 2]) #  a[2 : -5 : 2]  --->  string  from  indexes  2  to  -6  in  steps  of  2  i.e.  ''
print(a [ : 0 : -1]) #  a[-1 : 0 : -1]  --->  string  from  indexes  -1  to  1  in  steps  of  -1  i.e.  ''
print(a [-5 : 0 : -2]) #  a[-5 : 0 : -2]  --->  string  from  indexes  -5  to  1  in  steps  of  -2  i.e.  ''

'''
Write  a  function  to  concatenate  two  strings  separated  by  space  but  swap  first  two
characters  of  the  two  strings.
Assume  that  each  string  has  a   minimum  of  two  characters

Let  inputs  be  Java  and  Python
What  are  the  outputs ?  --->  Pyva<space>Jathon
'''
def  concat(a, b):
	'''
	How  to  return  the  result  (or)  message
	'''
	string1 = b[:2] + a[2:]
	string2 = a[:2] + b[2:]
	return string1, string2


# End  of  the  function	
n1 = input('Enter the 1st string :') # How  read  1st  string
n2 = input('Enter the 2nd string :') # How  read  2nd  string
b = concat(n1, n2) # How  to  call  concat()  function
print(b[0], b[1]) # How  to  print  the  result

'''
Write  a  function  to  return  first  two  and  the  last  two  characters  of  the  string
Return  an  empty  string  if  string  has  less  than  four  characters

1) Let  input  be  PYTHON
    What  is  the  output ?  ---> PYON

2) Let  input  be  Hyd
    What  is  the  output ?  --->  Nothing
'''
def  first_last(string):
    '''
	How  to  return  first  two  and  last  two  characters  of  the  string  and 
	return  an  empty  string  if  string  has  <  4  characters
    '''
    if len(string) < 4:
        return ''
    return string[:2] + string[-2:]
# End  of  the  function	
n = input('Enter any string : ') # How  to  read  a  string
a = first_last(n) # How  to  call  first_last()  function
print(a) # How  to  print  the  result

'''
Write  a  program  to  print  all  the  rotations  of  the  string

Let  input  be  SPACE    
What  are  the  outputs ?  --->  SPACE
										          PACES
												  ACESP
												  CESPA
												  ESPAC
'''
def  rotate(string):
	'''
	How  to  print  all  the  rotations  of  string
	'''
	a = string 
	print(string)
	while True:
		string = string[1:] + string[0]
		if string != a:
			print(string)
		else:
			break
#	End  of  the  function
n = input('Enter the string : ') # How  to  read  a  string
rotate(n) # How  to  call  rotate()  function

'''
Write  a  function  to  merge  two  strings  to  form  a  new  string

1) Let  inputs  be    HYD   and   VAMSI
   What  is  the  output  ?  --->  HVYADMSI

             0     1    2
a  --->   H     Y    D

              0    1     2     3    4
b  --->    V    A    M    S    I


i       a[i]        b[i]          c
--------------------------------------------------------
                                    ''
0      'H'         'V'         '' + 'H' + 'V' =  'HV'      									

1      'Y'         'A'         'HV' + 'Y' + 'A' =  'HVYA'      									

2      'D'         'M'         'HVYA' + 'D' + 'M' =  'HVYADM'      									
--------------------------------------------------------
Concatenate  remainging  characters   of  the  other  string  to  object  'c'
What  is  the  final  result ?  --->  'HVYADMSI'
'''
def  merge(a, b):
   '''
   How  to  return  merge  of  the  two  strings
   '''
   result = ''
   for i in range(len(max(a, b))):
      result += a[i:i+1] + b[i:i+1]
   return result
# End  of  the  function		
a = input('Enter 1st string : ') # How  to  read  1st  string
b = input('Enter 2nd string : ') # How  to  read  2nd  string
c = merge(a,b) # How  to  call  merge()  function
print('Merged string : ' ,c) # How  to  print  the  result

# len()  function  demo  program  (Home  work)
print(len('Hyd'))  # 3
print(len('Rama Rao')) # 8
print(len('9247')) # 4
print(len('+-$')) # 3
print(len('')) # 0
print(len(' ')) # 1
print(len('A2#')) # 3
print(len(3456)) # ERROR becoz it is a sequence
print('Sec'. len()) # ERROR len() is function not a method


'''
What  does  len(str)  do  ?  ---> Returns  number  of  characters  in  the  string
'''

# chr()  function  demo  program
print(chr(65))  #  Converts  unicode  value  65  to  'A'
print(chr(90)) # Converts  unicode  value  90  to  'Z'
print(chr(97)) # Converts  unicode  value  97  to  'a'
print(chr(122)) # Converts  unicode  value  122  to  'z'
print(chr(48)) # Converts  unicode  value  48  to  '0'
print(chr(57)) # Converts  unicode  value  57  to  '9'
print(chr(36)) # Converts  unicode  value  36  to  '$'
print(chr(32)) # Converts  unicode  value  32  to  ' '



'''
What  does  chr(x)  do ?  ---> Returns  that  character  whose  unicode  value  is  'x'
'''

# ord()  function  demo  program
print(ord('A'))  #  Unicode  value  of  'A'  i.e. 65
print(ord('Z')) # Unicode  value  of  'Z'  i.e. 90
print(ord('a')) # Unicode  value  of  'a'  i.e. 97
print(ord('z')) # Unicode  value  of  'z'  i.e. 122
print(ord('0')) # Unicode  value  of  '0'  i.e. 48
print(ord('9')) # Unicode  value  of  '9'  i.e. 57
print(ord('$')) # Unicode  value  of  '$'  i.e. 36
print(ord(' ')) # Unicode  value  of  ' '  i.e. 32



'''
ord()  function
------------------
1) What  does  ord(ch)  do ?  --->  Returns  unicode  value  of  the  character

2) What  are  the  unicode  values  of  'A'  -  'Z' ?  --->  65  to  90
    What  are  the  unicode  values  of  'a'  -  'z' ?  --->  97  to  122
    What  are  the  unicode  values  of  '0'  -  '9' ?  ---> 48  to  57

3) What  is  another  name  of  unicode ?  ---> Extended  Ascii

4) chr()  and  ord()  are  quite  opposite  functions
'''

'''
Input : A4M3Z5D2

Output :  AEMPZ_DF

 0     1     2     3    4    5    6     7
 A    4     M    3    Z    5    D     2


Iteration        i       a[i]      a[i + 1]         out
--------------------------------------------------------------------------------
                                                             ''
     
	 1               0        'A'         '4'           '' + 'A' + 'E' = 'AE'
     
	 2              2        'M'         '3'           'AE' + 'M' + 'P' = 'AEMP'
	 
	 3              4        'Z'         '5'           'AEMP' + 'Z' + '_' = 'AEMPZ_'
	 
	 4              6        'D'         '2'           'AEMPZ_' + 'D' + 'F' = 'AEMPZ_DF'                                                             
-----------------------------------------------------------------------------------
Hint: Use  chr()  and  ord()  functions
'''
def  next(a):
	'''
	How  to  return  the  result  (or)  message
	'''
	result =  ''
	for i in range(0, len(a), 2):
		temp = chr(ord(a[i]) + int(a[i+1]))
		result += a[i] + temp
	return result

# End  of  the  function		
n = input('Enter the string with number as alternative : ') # How  to  read  string
b = next(n) # How  to  call  next()  function
print(b) # How  to  print  the  result