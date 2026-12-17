'''
Write  a  program  to  print  distinct  vowels  of  the  string  by  using  set

1) Let  input  be  RamA  Rao
    What  is  the  output  ?  --->  AO  (case  is  ignored)

2) Both  input  and  output  are  strings
'''
def  vowels(str):
	'''
	How  to  return  distinct  vowels  of  the  string  by  using  set
	'''
	a = str.upper()
	b = {x for x in a if x in 'AEIOU'}
	c = ''.join(b)
	return c
# End  of  the  function	
a = input('Enter any string : ') # How  to  read  a  string
b = vowels(a) # How  to  call  vowels()  function
print(b) # How  to  print  the  result

#  How  to  access  values  of  dictionary (Home  work)
a  =  {'Empno'  :  25 ,  'Ename'  :  'Rama  Rao'  ,  'Sal'  :  1000.65  }
print(a['Empno'])
print(a['Ename'])
print(a['Sal'])

# How  to  modify  values  of  dictionary  (Home  work)
a  =  {'Empno'  :  25,  'Ename'  :  'Rama  Rao'  ,  'Sal'  :  1000.65  }
print(a)
print(id(a))
a['Sal'] = 2000 # How  to  modify  1000.65  to  2000
a['Ename'] = 'Sita' # How  to  modify  'Rama  Rao'  to  'Sita'
a['Empno'] = 35 # How  to  modify  25   to  35
print(a)
print(id(a))

#  How  to  append  key : value  pairs  to dictionary  (Home  work)
a  =  {'Empno'  :  25,  'Ename'  :  'Rama  Rao'  ,  'Sal'  :  1000.65  }
print(a)
a['Gender'] = 'M' # How  to  append  'Gender' : 'M'  to  dictionary  'a'
a['Married'] = True # How  to  append  'Married' :  True  to  dictionary  'a'
print(a)

# Find  outputs (Home  work)
a = { }
a[10] = 'Rama' # How  to  append  10 : 'Rama'  to  dictionary  'a'
a[20] = 'Sita' # How  to  append  20 : 'Sita'  to  dictionary  'a'
a[15] = 'Rajesh' # How  to  append  15 : 'Rajesh'  to  dictionary  'a'
a[18] = 'Kiran' # How  to  append  18 : 'Kiran'  to  dictionary  'a'
print(a)

# How  to  remove  key : value  pairs  of  dictionary  (Home  work)
a =  {'Empno'  :  25,  'Ename'  :  'Rama  Rao'  ,  'Sal'  :  1000.65  }
print(a)
del a['Sal'] # How  to  remove  'Sal' : 1000.65  from  dictionary  'a'
print(a)

#  in  and  not  in  operators  (Home  work)
a =  {10 : 20 , 30 : 40 , 50 : 60 , 70 : 80}
print(30  in  a . keys()) # True
print(60  in  a . keys()) # False
print(60  in  a . values()) # True
print(30  in  a . values()) # False
print(50  in  a) # True
print(20  in  a) # False
print(70  not  in  a . keys()) # False
print(40  not  in  a . values()) # False
print(25  not  in  a) # True

# What  are  the  outputs  if  input  is  {10: 'A', 20: 'B', 15: 'C' , 20 : 'D'}
a = input('Enter  dictionary  :  ')
print(a) # {10: 'A', 20: 'B', 15: 'C' , 20 : 'D'}
print(type(a)) # <class 'str'>
b = eval(a) 
print(b) # {10: 'A', 20: 'B', 15: 'C' , 20 : 'D'}
print(type(b)) # <class 'dict'>

#  *   and  **  operators  demo  program
a = {10 : 'Rama' , 20 : 'Sita' , 15 : 'Rajesh' , 18 : 'Kiran'}
b = {*a} 
print(b) # {10, 20, 15, 18}
print(type(b)) # <class 'set'}
c = {**a} 
print(c) # {10 : 'Rama' , 20 : 'Sita' , 15 : 'Rajesh' , 18 : 'Kiran'}
print(type(c)) # <class 'dict'>
print(a   is   c) # False
print(a  ==   c) # True

#  Find  outputs  (Home  work)
a = {10 : 'Rama' , 20 : 'Sita' , 15 : 'Rajesh' , 18 : 'Kiran'}
b = {**a}
print(b) # {10 : 'Rama' , 20 : 'Sita' , 15 : 'Rajesh' , 18 : 'Kiran'}
print(a  is  b) # False
print(a  ==  b) # True
c = a
print(a  is   c) # True
print(a  ==  c) # True

# Find  outputs  (Home  work)
a = {10 : 'Rama' , 20 : 'Sita' , 15 : 'Rajesh'}
b = {18 : 'Kiran' , 14 : 'Amar' , 20  : 'Manohar'}
c = {25 : 'Ramesh' , 19 : 'Krishna' , 15 : 'Radha' , 14 : 'Srinivas'}
d = {*a , *b , *c} 
print(d) # {10, 20, 15, 18, 14, 25, 19}
print(type(d)) # <class 'set'>
e = {**a , **b , **c} 
print(e) # {10 : 'Rama' , 20 : 'Manohar' , 15 : 'Radha', 18 : 'Kiran' , 14 : 'Srinivas', 25 : 'Ramesh' , 19 : 'Krishna'}
print(type(e)) # <class 'dict'>

#  Find  outputs  (Home  work)
a = {10 : 20 , 30 : 40}
b = {30 : 50 , 10 : 60}
print(a + b) # ERROR cause dict can't use + operator
c = {**a , **b} 
print(c) # {10 : 60 , 30 : 50}
d = a | b
print(d) # {10 : 60 , 30 : 50}

'''
(Home  work)
Write  a  program  to  create  a  dictionary  with  emp  names  and  salaries

Hint:  Append  each  emp  name  and  salary  to  dictionary  'a'
'''
def  create_dict(n):
	'''
	How  to  return  dict  with  user  inputs
	'''
	a = {}
	ctr = 0
	while ctr != n:
		b = input('Enter the employee name : ')
		c = float(input('Enter the employee salary in form of float or int'))
		a[b] = c
		ctr += 1
	return a
# End  of  the  function
a = int(input('Enter the how many employees you want to enter : ')) # How  to  read  number  of  employees
b = create_dict(a) # How  to  call  create_dict()  function
print(b)  # How  to  print  the  result

''' (Home  work)
Write  a  program  to  convert  a  string  to  dictionary

Input :  "Emp no = 25 , Emp name = Rama  Rao , sal = 10000.0 , gender = m"

What  is  the  output ?  --->  {Emp no : 25 , Emp name  :  Rama Rao , sal : 10000.0 , gender : m}

Hint :  Use  split()  method  twice
'''
def  str_to_dict(a):
	'''
	How  to  convert  string  to  dictionary  and  return  dictionary
	'''
	b = a.split(',')
	dic = {}
	for i in b:
		c = i.split('=')
		dic[c[0]] = c[1]
	return dic
# End  of  the  function	
a = input('Enter string with arg1 = value1 , arg2 = value2 , arg3 = value3, ... : ') # How  to  read  string
b = str_to_dict(a) # How  to  call  str_to_dict()  function
print(b) # How  to  print  the  result

# len()  function  demo  program  (Home  work)
a  =  {'Empno'  :  25,  'Ename'  :  'Rama  Rao'  ,  'Sal'  :  1000.65  }
print(len(a)) # 3
b = {}
print(len(b)) # 0


'''
What  does  len(dict)  do ?  --->  Returns  number  of  key : value  pairs  in  the  dictionary
'''

# sum()  function demo  program  (Home  work)
a = {10 : 20 , 30 : 40 , 50 : 60}
print(sum(a . keys())) # 90
print(sum(a . values())) # 120
print(sum(a)) # 90 
print(sum(a . items())) # ERROR tuples can't be added

# max()  and  min()   functions  demo  program  (Home  work)
a = {10 : 20 , 30 : 25 , 40 : 5 , 7 : 28 , 9 : 50}
print(max(a . keys())) # 40
print(min(a . keys())) # 7
print(max(a . values())) # 50
print(min(a . values())) # 5
print(max(a . items())) # (40, 5)
print(min(a . items())) # (7, 28)
print(max(a)) # 40
print(min(a)) # 7

# dict()  function  demo program (Home  work))
a = [ (10 , 'Hyd') , (20 , 'Sec') , (15 , 'Cyb') , (20 , 'Pune')]
b = dict(a)
print(b) # {10 : "Hyd", 20 : "Pune", 15 : "Cyb"}
c = ( ['R' , 'Red'] , ['G' , 'Green'] , ['B' , 'Blue'] , ['G' , 'Gray'])
d = dict(c)
print(d) # {"R" : "Red", "G" : "Gray", "B" : "Blue"}
e = [[10 , 20 , 30] , [40 , 50 , 60] , [70 , 80 , 90]]
#print(dict(e)) # ERROR cause more than 2 in nested list
f = [[10] , [20] , [30]]
#print(dict(f)) # ERROR cause there is only one element in inner lists
#print(dict([10 , 20])) # {10 : 20} <---------
g = [[10 , [20 , 30]] , [40 , [50 , 60]] , [70 , [80 , 90]]]
print(dict(g)) # {10 : [20, 30], 40 : [50, 60], 70 : [80, 90]}
h = [[[10 , 20] , 30] , [[40 , 50] , 60] , [[70 , 80] , 90]]
#print(dict(h)) # ERROR key must be mutable element
i = [[(10 , 20) , 30] , [(40 , 50) , 60] , [(70 , 80) , 90]]
print(dict(i)) # {(10, 20) : 30, (40, 50) : 60, (70, 80) : 90}
j = dict(x = 10 , y = 20 , z = 15) 
print(j) # {x : 10, y : 20, z : 15}


'''
dict()  function
------------------
1) What  is  the  argument  of  dict()  function ?  --->											
											Nested  sequence  such  as  list  of  tuples , list  of  lists , tuple  of  tuples , tuple  of  lists,
											set  of  tuples  and  so  on

2) What  does  dict(nested-sequence)  do ?  --->  Converts  nested  sequence  to  dictionary

3) How  many  elements  can  each  inner  sequence  have ?  --->  Exactly  two  elements
    What  are  the  two  elements  of   each  inner  sequence ?  ---> key  and   value

4) Is  dict(sequence)  valid ?  --->  No  becoz  argument  should  be  a  nested  sequence
'''

# sorted()  function  (Home  work)
a = {10 : 'Red' , 20 : 'Green' , 15 : 'Blue' , 18 : 'Yellow' , 5 : 'White'}
b = sorted(a . keys()) 
print(b) # [5, 10, 15, 18, 20]
c = sorted(a . values())
print(c) # ['Blue', 'Green', 'Red', 'White', 'Yellow']
d = sorted(a . items())
print(d) # [(5, 'White'), (10, 'Red'), (15, 'Blue'), (20, 'Green')]
f  = sorted(a  , reverse = True)
print(f) # [20, 18, 25, 10, 5]
print(a) # {10 : 'Red' , 20 : 'Green' , 15 : 'Blue' , 18 : 'Yellow' , 5 : 'White'}

'''
Write  a  program  to  sort  dictionary  wrt  keys  (Home  work)

1) Let  input  be   {10 : 'A' , 20 : 'B' , 15 : 'C' , 5 : 'D' , 12 : 'E'}
    What  is  the  output ?  ---> {5 : 'D' , 10 : 'A' ,  12 : 'E' ,  15 : 'C' , 20 : 'B'}

2) Both  input  and  output  are  dictionaries

3) Hint:  Use  sorted()  function
'''
def  sort(a):
	'''
	How  to  sort  dict  'a'  and  return  the  sorted  dict
	'''
	b = sorted(a.items())
	c = dict(b)
	return c
# End  of  the  function	
a = eval(input('Enter Dictionary : ')) # How  to  read  dictionary
b = sort(a) # How  to  call  sort()  function
print(b) # How  to  print  the  result

# clear()  method  demo  program (Home  work)
a = {10 : 20 , 30 : 40 , 50 : 60}
print(a) # {10 : 20 , 30 : 40 , 50 : 60}
a . clear()
print(a) # {}
del  a
print(a) # ERROR no a object

# copy()  method demo  program  (Home  work)
a = {'R' : 'Red' , 'G' : 'Green' , 'B' : 'Blue'}
b = a . copy()
print(b) # {'R' : 'Red' , 'G' : 'Green' , 'B' : 'Blue'}
print(a  is  b) # False
print(a  ==  b) # True

#  keys()  method  demo  program
a = {10 : 'Hyd' , 20 : 'Sec' , 15 : 'Cyb' , 18 : 'Pune'}
b = a . keys() 
print(b) # [10, 20, 15, 18]
print(type(b)) # <class 'list'>
for  x  in   b:
        print(x) 

'''
1) What  does  keys()  method  do  --->  Returns  dict_keys  object  which  has  list  of  all  the  dictionary  keys
'''

# values()  method  demo  program
a = {10 : 'Hyd' , 20 : 'Sec' , 15 : 'Cyb' , 18 : 'Pune'}
b = a . values()
print(b) # ['Hyd', 'Sec', 'Cyb', 'Pune']
print(type(b)) # <class 'List'>
for  x   in   b:
	print(x)




'''
1) What  does  values()  method  do  --->  Returns  dict_values  object  which  has  list  of  all  the  dictionary  values
'''

#  items()  method  demo  program
a = {10 : 'Hyd' , 20 : 'Sec' , 15 : 'Cyb' , 18 : 'Pune'}
b = a . items() 
print(b) # [(10, 'Hyd'), (20, 'Sec'), (15, 'Cyb'), (18, 'Pune)]
print(type(b)) # <class 'list'>
for  x   in   b:
        print(x) # Tuples are printed
for  x , y   in  b:
        print(x , y , sep = ' ... ') # Elements of tuple are printed

'''
1) What  does  items()  method  do  --->  Returns  dict_items  object  which  has  list  of  tuples

2) What  are  the  two  elements  of  each  tuple ?  --->  (key , value)
'''

# Find  outputs (Home  work)
a = {'AB' : 'Hyd' ,  'CD' : 'Sec' ,  'EF' : 'Cyb' ,  'GH' : 'Pune'}
for  x , y   in  a . items():  
       print(x , y , sep = ' ... ')  # Elements of tuple are printed
print()	   
for  x , y   in  a . keys():  
       print(x , y , sep = ' ... ')  # A...B 
print()	   
for  x , y   in  a: 
       print(x , y , sep = ' ... ') # A...B
print()	   
for  x , y , z   in  a . values():  
       print(x , y , z , sep = ' ... ') # ERROR cause at pune has 4 elements

#  Find  outputs  (Home  work)
a = {10 : 'Rama' , 20 : 'Sita' , 15 : 'Rajesh'}
x , y , z = a . keys()
print(x) # 10
print(y) # 20
print(z) # 15
print()
x , y , z = a . values()
print(x) # 'Rama'
print(y) # 'Site'
print(z) # 'Rajesh'
print()
x , y ,  z = a . items()
print(x) # (10, "Rama")
print(y) # (20, 'Sita')
print(z) # (15, 'Rajesh')
print()
(rno1 , sname1) , (rno2 , sname2) , (rno3 , sname3) = a . items()
print(rno1 , sname1) # 10 Rama
print(rno2 , sname2) # 20 Sita
print(rno3 , sname3) # 15 Rajesh

'''
(Home  work)
Write  a  program  to  determine  frequency  of  each  alphabet  in  the  string   in  alphabetical  order
(ignoring  the  case)

Let  input  be   RamA raO
What  is  the  output ?  --->  {'A' : 3 , 'M' : 1 , 'O' : 1 , 'R' : 2}  in  alphabetical  order
'''
def   frequency(str):
	'''
	How  to  return  dict  consisting  of  each  alphabet  and  its  frequency 
	'''
	a = str.upper()
	b = {x: a.count(x) for x in sorted(set(a)) if x != ' '}
	return b
# End  of  function	
Input = input('Enter the String : ') # How  to  read  string
b = frequency(Input) # How  to  call  frequency()  function
print(b) # How  to  print  the  result

# Find outputs (Home  work)
a = [ ('R' , 'Red') , ('G' , 'Green') , ('B' , 'Blue')]
b = {'Y' : 'Yellow', 'G' : 'Gray'}
b . update(a) 
print(b) # {'Y' : 'Yellow', 'G' : 'Green', 'R' : 'Red', 'B' : 'Blue'}
a . update(b) # ERROR list doesn't have update method

#  Find  outputs  (Home  work)
a = [ (10 , 20 , 30) , (40 , 50 , 60) , (70 , 80 , 90)]
b = {}
b.update(a) # ERROR inner tuples should consists only 2 elements 
print(b) # {}
c = [(10,) , (20,) , (30,)]
b . update(c) # ERROR one element in inner tuple
print(b) # {}

# Find  outputs (Home  work)
d = {x : x ** 3   for    x   in  range(5)}
print(d) # {0 : 0, 1 : 1, 2 : 8, 3 : 27, 4 : 65}
print(type(d)) # <class 'dict'>

# Find outputs   (Home  work)
d = { x :  2 * x    for    x   in   range(5) }
print(d) # {0 : 0, 1 : 1, 2 : 4, 3 : 6, 4 : 8}

# Find outputs  (Home  work)
a = {10 : 'Rama' , 15 : 'Sita' , 18 : 'Rajesh' , 17 : 'Kiran' , 12 : 'Rama Rao'}
b = { k :  v  for   k , v  in   a .items()   if    k % 2 != 0}
print(b) # {15 : 'Sita', 17 : 'Kiran'}
c = {k : a[k]   for   k   in    a    if   a[k] . startswith('R')}
print(c) # {10 : 'Rama', 18 : 'Rajesh', 12 : 'Rama Rao'}

# Most  tricky  program
# Find  outputs  (Home  work)
a = { i : j   for   i   in   range(5 , 10)   for  j  in   range( i , 30)}
print(a) # {5 : 29, 6 : 29, 7 : 29, 8 : 29, 9 : 29}

'''
Write  a  program  to  convert  arabic  number  to   roman

1000 - M
900 -  CM
500 - D
400 - CD
100 - C
90 - XC
50 - L
40 - XL
10 - X
9 - IX
5 - V
4 - IV
1 - I

Input :  3878
Output : MMMDCCCLXXVIII
	

1) str = ''	 
    n = 3878

2) x = 3878 // 1000 = 3
	str = '' + 'M' * 3 = 'MMM'
	n = 3878 % 1000 = 878
	
3) x = 878 // 900  = 0
	str = 'MMM' + 'CM' * 0 = 'MMM'
	n = 878 % 900 =  878
 
4) x = 878 // 500 = 	1
    str =  'MMM' * 'D' * 1 = 'MMMD'
	n = 878 % 500 = 378
'''
def  arabic_roman(n):
	'''
	How  to  convert  arabic  number  to  roman  number  and  return  roman  number
	'''
	actual = n
	b = ''
	for i in range(len(lst1)):
		temp = actual // lst1[i]
		actual = actual % lst1[i]
		b += lst2[i] * temp
	return b

# End  of  the  function	
lst1 = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
lst2 = ['M', 'CM', 'D', 'CD', 'C', 'XC', 'L', 'XL', 'X', 'IX', 'V', 'IV', 'I']
a = int(input('Enter the number')) # How  to  read  arabic  number
b = arabic_roman(a) # How  to  call  arabic_roman()  function
print(b) # How  to  print  the  result

'''
Write  a  program  to  convert  roman  number  to  arabic  number
 
1) Input :  VIII
    Reverse  input : IIIV
    prev = 5
    sum = 0 + 1 + 1 + 1 + 5 = 8
	Output : 8

2) Input :  IX   
    Reverse  input : XI
	prev = 1
	sum = 0 + 10 - 1 = 9
	Output : 9

3) Input : MCMXCIV
    Reverse  input :  VICXMCM
	prev = 1000
	sum = 0  + 5 - 1 + 100 - 10 + 1000 - 100 + 1000 = 1994
	Output : 1994
	
4) What  should  be  done  if  the  value  of  char  is >=  prev ?  --->  Add  value  of  char  to sum
                                                                                                                    and
																										   store  value  of  the  char  in prev																													

5) What  should  be  done  if  the  value  of  char  is <  prev ?  --->  Subtract  value  of  char  from  sum
                                                                                                                   and
																										 store  value  of  the  char  in prev																																																							   
'''
def  roman_arabic(roman):
	'''
	How  to  convert  roman  number  to  arabic  number  and  return  arabic  number
	'''
	reverse = roman[::-1]
	prev = 0
	result = 0
	for x in reverse:
		index = lst2.index(x)
		value = lst1[index]
		if value >= prev:
			result += value
			prev = value
		else:
			result -= value
			prev = value
	return result

# End  of  the  function
lst1 = [1, 5, 10, 50, 100, 500, 1000]
lst2 = ['I', 'V', 'X', 'L' , 'C', 'D', 'M']
a = input('Enter roman number : ') # How  to  read  roman  number
b = roman_arabic(a) # How  to  call  roman_arabic()  function
print('Output :', b) # How  to  print  the  result