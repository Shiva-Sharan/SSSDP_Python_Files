'''
Modify  the  following  program  with  walrus  operator

Hint:  Call  index()  method  only  once
'''
a = [10 , 20 , 15 , 12 , 14 , 15 , 18 , 19 , 15 , 12 , 25]
i = -1
try:
	while  (i := a . index(15 , i + 1)):
		print(i)
except:
	print(F'15  is  found  {a . count(15)}  times ')

'''
(Tricky  program)
Write  a  function  to  determine  mode

1) What  is  mode ?  ---> The  element  which  is  repeated  maximum  number  of  times  in  the  list

2) Let  input  be  [12 , 20 , 18 , 15 , 10 ,  15 , 10 ,  15 ,  20 , 18 , 15 , 10 , 20 , 15 , 10]
    What  is  set(list) ?  --->	{12 , 20 , 18 , 15 , 10}
    How  many  times  is  first  element  12  repeated  in  the  list  ?  ---> 1
    How  many  times  is  2nd  element  20  repeated  in  the  list  ?  ---> 3
    How  many  times  is  3rd  element  18  repeated  in  the  list  ?  --->  2
    How  many  times  is  4th  element  15  repeated  in  the  list  ?  --->  5
    How  many  times  is  last  element  10  repeated  in  the  list  ?  --->  4
    What  is  the  mode  ?  --->  15

3) mode = 15
    ctr =  5
'''
def  mode(a):
	'''
	How  to  return  the  mode
	'''
	b = set(a)
	mode = ctr = 0
	for i in b:
		c = a.count(i)
		if ctr < c:
			ctr = c
			mode = i
	return mode

    
# End  of  the  function	
a = eval(input('Enter  List  :   '))
print('Mode : ' ,  mode(a))

#  Nested  List  demo  program  (Home  work)
a = [[10 , 20 , 30 ,  40]  ,  [50 , 60 ,  70 , 80]  ,  [90 , 100 , 110 , 120] ]
print(a) # [[10 , 20 , 30 ,  40]  ,  [50 , 60 ,  70 , 80]  ,  [90 , 100 , 110 , 120] ]
print(len(a)) # 3
print(a[0])
print(a[1])
print(a[2])
print(a[0][2])
print(a[1][3])
print(a[2][1])

#  Find  outputs  (Home  work)
a=[ [10 , 20] , [30 , 40 , 50] , [60 , 70 , 80 , 90]]
print(a[0])
print(a[1])
print(a[2])
print(len(a[0]))
print(len(a[1]))
print(len(a[2]))

#  How  to  print  nested  list  in  differnent  ways
a = [[10 , 20] , [30 , 40 ,  50] , [60 , 70 , 80 , 90]]
print('Nested list  with  print function')
print(a)
print('Each  inner  list   of   outer  list  without  indexes')
# How  to  print  each  inner  list  of  list  'a'  without  using  indexes  (with  for  loop)
for i in a:
    print(i)
print('Elements  in  the  form   of  matrix   without  using  indexes')
# How  to   print  elements  of  each  inner  list  without  using  indexes  in  matrix style  (with  nested  loop)
for i in a:
    for j in i:
        print(j, end=' ')
    print()
print('Elements  in  the  form   of  matrix  using  indexes')
# How  to   print  elements  of  each  inner  list  using  indexes  in  matrix style (with  nested  loop)
for i in range(len(a)):
    for j in range(len(a[i])):
        print(a[i][j], end = ' ')
    print()

#  Find  outputs (Home  work)
a = [[10 , 20] , [30 , 40] , [50 , 60] , [70 , 80]]
for  x  in  a:
    print(x) # [10 , 20]  [30 , 40]  [50 , 60]  [70 , 80]
print()
for  x , y  in  a:
	print(x , y , sep = '...') # 10...20 30...40 50...60 70...80

#  Find  outputs (Home  work)
a = [[10 , 20 , 30] , [40 , 50 , 60] , [70 , 80 , 90]]
for  x  in  a:
    print(x) # [10 , 20 , 30]  [40 , 50 , 60]  [70 , 80 , 90]
print()
for  x , y ,  z  in   a:
	print(x , y , z , sep = '...') # 10...20...30 40...50...60 70...80...90

#  Find  outputs (Home  work)
a = [[10 , 20] , [30 , 40 , 50] , [60 , 70 , 80 , 90]]
for  x  in  a:
	print(x) # [10 , 20]  [30 , 40 , 50]  [60 , 70 , 80 , 90]
for  x , y  in  a:
	print(x , y ,	sep = '...') # ERROR for 2nd iterarion

#  Find  outputs  (Home  work)
a = [[]]
print(a[0])
print()

#  Find  outputs (Home  work)
a = [[10 , 20] , [30 , 40 , 50] , [60 , 70 , 80 , 90]]
for  x , y , *z in  a:
	print(x , y ,	z , sep = '...')  # 10...20...[] 30...40...[50] 60...70...[80, 90]
print()	
for  x , *y , z in  a:
	print(x , y ,	z , sep = '...') # 10...[]...20 30...[40]...50 60...[70,80]...90
print()	
for  *x , y , z in  a:
	print(x , y ,	z , sep = '...') # []...10...20 [30]...40...50 [60,70]...80...90
print()	
for  *x , y , *z in  a: 
	print(x , y ,	z , sep = '...') # ERROR only 1 star is allowed

# Tricky  program
#  Find  outputs (Home  work)
a = [[10 , 20] , [30 , 40 , 50] , [60 , 70 , 80 , 90]]
print(a) # [[10 , 20] , [30 , 40 , 50] , [60 , 70 , 80 , 90]]
b = a . copy()
a[0][1] = 25
a[1][2] = 55
a[2][3] = 95
print(b) # [[10 , 20] , [30 , 40 , 50] , [60 , 70 , 80 , 90]]

'''
Write  a  function  to  return  transpose  a  matrix
  
1) Let  input  be  [[10 , 20 ,  30] , [40 , 50 , 60]]
	What  is  the  output  ?  --->  [[10 , 40] , [20 , 50] , [30 , 60]]	
'''
# a = eval(input('Enter you matrix :'))
def t_matrix(a):
    b = []
    for i in range(len(a[0])): 
        c = []
        for j in range(len(a)):
            c.append(a[j][i])
        b.append(c)
    return b

a = eval(input('Enter matrix : '))
b = t_matrix(a)
print(b)

#  Find  outputs  (Home  work)
a = [[10 , 'Rama' , 1000.0] , [20 , 'Sita' , 2000.0] , [15 , 'Rajesh' , 3500.0] , [18 , 'Kiran' , 2800.0] , [5 , 'Amar'  ,5000.0] ]
print(sorted(a)) # [[5 , 'Amar'  ,5000.0], [10 , 'Rama' , 1000.0], [15 , 'Rajesh' , 3500.0], [18 , 'Kiran' , 2800.0], [20 , 'Sita' , 2000.0]]
print(sorted(a , reverse = True)) # [[20 , 'Sita' , 2000.0], [18 , 'Kiran' , 2800.0], [15 , 'Rajesh' , 3500.0], [10 , 'Rama' , 1000.0] , [5 , 'Amar'  ,5000.0]]
print(a) # [[10 , 'Rama' , 1000.0] , [20 , 'Sita' , 2000.0] , [15 , 'Rajesh' , 3500.0] , [18 , 'Kiran' , 2800.0] , [5 , 'Amar'  ,5000.0] ]

# Write  a  program  to  create  a  list  with  cubes  of  2 , 4 , 6 , 8 , 10  with  list  comprehension (Home  work)
a = [x**3 for x in range(2, 11, 2)]
print(a) 

'''
(Home  work)
Write  a  program  to  extract  1st  character  of  each  string  in  capital  letters  in  a  list  of  srings  without  comprehension

Let  input  be   ['hyd' , 'pune' , 'chennai' , 'vijayawada']
What  is  the  output ?  ---> ['H' , 'P' , 'C' , 'V']
'''
a = eval(input('Enter the list : '))
b = []
for i in a:
    for j in range(1):
        b.append(i[j].upper())
print(b)

'''
(Home  work)
Repeat   previous  program  with  comprehension

Input :  ['hyd' , 'pune' , 'chennai' , 'vijayawada']

Output :  ['H' , 'P' , 'C' , 'V']
'''
a = eval(input('Enter the list : '))
b = [a[i][0].upper() for i in range(len(a))]
print(b)

'''
Write  a  program  to  append  each  word  of  the  sentence  and  its  length  to  a  list
(word  should  be  in  capital  letters)  without  comprehension

Let  input  be   hyd  is  green  city
What  is  the  output ?  --->  [['HYD' , 3] , ['IS' , 2] , ['GREEN' , 5] , ['CITY', 4]]
'''
a = input('Enter the list : ').split()
b = []
for i in a:
    b.append([i.upper(), len(i)])
print(b)

'''
(Home  work)
Repeat   previous  program  with  comprehension

Input :  hyd  is  green  city

Output :  [['HYD' , 3] , ['IS' , 2] , ['GREEN' , 5] , ['CITY' , 4]]
'''
a = input('Enter the list : ').split()
b = [[x.upper(), len(x)] for x in a]
print(b)

'''
Write  a  program  to  add  two  lists  of  unequal  length  without  comprehension

Let  1st  list  be  [10 , 20 , 30 , 40 , 50 , 60 , 70]  and  2nd  list  be  [100 , 200 , 300 , 400]
What  is   the  result ?  --->  [10 + 100 , 20 + 200 , 30 + 300 , 40 + 400]
'''
a = eval(input('Enter 1st list : '))
b = eval(input('Enter 2nd list : '))
c = []
for i in range(min(len(a), len(b))):
    c.append(a[i]+b[i])
print(c)

'''
(Home  work)
Repeat   previous  program  with  comprehension

Input1 : [10 , 20 , 30 , 40 , 50 , 60 , 70]
Input2 :  [100 , 200 , 300 , 400]
Output :  [110 , 220 , 330 , 440]
'''
a = eval(input('Enter 1st list : '))
b = eval(input('Enter 2nd list : '))
c = [a[i]+b[i] for i in range(min(len(a), len(b)))]
print(c)

'''
Write   a  program  to  initialize  a  nested  list  with  zeroes  without  comprehension

Let inputs  be  3  and  4
What  is  the  output ?  --->  [[0 , 0 , 0 , 0] , [0 , 0 , 0 , 0] , [0 , 0 , 0 , 0]]

Hint:  Use  repetition  operator  *
'''
a = int(input('Enter number of lists in list : '))
b = int(input("Enter number of 0's in nested list : "))
c = []
for i in range(a):
    c.append([0]*b)
print(c)

'''
(Home  work)
Repeat   previous  program  with  comprehension

Inputs :  3  and  4

Output :  [[0 , 0 , 0 , 0] , [0 , 0 , 0 , 0] , [0 , 0 , 0 , 0]]
'''
a = int(input('Enter number of lists in list : '))
b = int(input("Enter number of 0's in nested list : "))
c = [[0]*b for x in range(a)]
print(c)

#  Write   a  program  to  print  even  numbers  between  1  and  20  with  comprehension
a = [x for x in range(2,21,2)]
print(a)

'''
Repeat  previous  program  with  comprehension  and  without  using  if

Output: [Even  numbers  between  1  and  20]
'''
a = []
for i in range(1, 21):
    if i % 2 == 0:
        a.append(i)
print(a)

'''
Write  a  program  to  print  those  squares  of  1 , 2 , 3 , 4 , ... 20  which  are  divisible   by  2  with  comprehension

What  is  the  output ?  --->  [4 , 16 , 36 , ... ,  400]
'''
a = [x**2 for x in range(2,21,2)]
print(a)

#  Repeat  previous  program  with  comprehension  and  without  using  if
a = []
for i in range(1,21):
    if i % 2 == 0:
        a.append(i**2)
print(a)

'''
Write  a  program  to  concatenate  each  character  of  1st  string  with  every  character  of   2nd  string  with  comprehension

Let  1st string  be  HYD  and   2nd string  be   PUNE
What  is  the  result  ?  --->  ['HP' , 'HU' , 'HN' , 'HE' , 'YP' , 'YU' , 'YN' , 'YE' , 'DP' , 'DU' , 'DN' , 'DE']

Hint: Same  as  previous  program
'''
a = input('Enter 1st string : ')
b = input('Enter 2nd string : ')
d = [i+j for i in a for j in b]
print(d)

'''
Write  a  program  to  convert  a  nested  list  to  list  without  comprehension

Let  input  be  [ [10 , 20] , [30 , 40 , 50] , [60 , 70 , 80 , 90]]
What  is  the  output ?  --->  [10 , 20 , 30 , 40 , 50 , 60 , 70 , 80 , 90]
'''
a = eval(input('Enter nested list : '))
b = []
for i in a:
    b += i
print(b)

'''
Write  a  program  to  convert  a  nested  list  to  list  with  comprehension

Let  input  be  [ [10 , 20] , [30 , 40 , 50] , [60 , 70 , 80 , 90]]

What  is  the  output ?  ---> [10 , 20 , 30 , 40 , 50 , 60 , 70 , 80 , 90]
'''
a = eval(input('Enter nested list : '))
b = [j for x in a for j in x]
print(b)

# Find  outputs (Home  work)
a = [[10 , 20] , [30 , 40 , 50] , [60 , 70 , 80 , 90]]
b = [ x  for  x  in  a  for  y  in  x]
print(b) # [10, 20], [10, 20], [30 , 40 , 50], [30 , 40 , 50], [30 , 40 , 50], [60 , 70 , 80 , 90], [60 , 70 , 80 , 90], [60 , 70 , 80 , 90], [60 , 70 , 80 , 90]

#  Nested  comprehension  demo  program (Home  work)
a = [ [ j  for   j  in   range(i)]   for   i   in   range(5)]
print(a) # [[], [0], [0,1], [0,1,2], [0,1,2,3]]

'''
Write  a  program  to  determine  elements  which  are  closer  to  zero

Array  :     5      -5      0       7     -7     3    -3
            0        1       2      3      4      5     6

Which  elements  are  closer  to  zero ?  --->  [-3 , 3]
'''
def  closer_to_zero(a):	
	'''
	How  to  return  list  of  two  elements  which  are  closer  to  zero
	'''
	n = [i for i in a if i < 0]
	p = [i for i in a if i > 0]		
	return [max(n), min(p)]
# End  of  the  function
a = eval(input('Enter the list with +ve and -ve elements')) # How  to  read  a  list  of  +ve  and  -ve  elements
b = closer_to_zero(a) # How  to  call  closer_to_zero()  function
print(b) # How  to  print  the  result