#  Variable  number  of  arguments  demo  program
def   f1(*t):
	print(t)
	print(type(t))
	print(len(t))
	print()
# End  of  the  function
f1(10 , 20 , 15 , 18) # (10, 20, 15, 18) <> <class 'tuple'> <> 4 <> 
f1() # () <> <class 'tuple'> <> 0 <> 
f1([10 , 20] , (30 , 40 , 50) , {60 , 70 , 80 , 90}) # ([10 , 20] , (30 , 40 , 50) , {60 , 70 , 80 , 90}) <> <class 'tuple'> <> 3 <> 
f1('Hyd') # ('Hyd',) <> <class 'tuple'> <> 1 <> 
tpl = (100 , 200 , 150) 
f1(tpl) # ((100 , 200 , 150),) <> <class 'tuple'> <> 1
f1(t = (10 , 20 , 30)) # ERROR cause KA is not accepted 

#Find  outputs (Home  work)
def   f1(a = 25  , *b):
        print(F'a : {a}  \t   b  :  {b} ')
# End  of  the  function
f1(10 , 20 , 30 , 40) # a : 10 <tab> b : (20, 30, 40)
f1(50 , 60) # a : 50 <tab> b : (60,)
f1(70) #  a : 70 <tab> b : ()
f1(a = 80) # a : 80 <tab> b : ()
f1(b = (10 , 20 , 30) , a = 40) # ERROR b should be PA
f1() # a : 25 <tab> b : ()
f1(a = 10 , (20 , 30 , 40)) # ERROR KAPA
f1(25 , b = (10 , 20 , 30)) # ERROR KA is not accepted 
f1(25 , a = (10 , 20 , 30)) # a : (10, 20, 30) <tab> b : (25,) <-------
f1((10 , 20 , 30) , 10 , 20 , 30) # a : (10, 20, 30) <tab> b : (10, 20, 30)
f1(a = (10 , 20 , 30) , 10 , 20 , 30)  # ERROR KAPA

'''
Write  a  function  to  determine  average  of  arguments  passed  to  the  function (Home  work)
tpl = (10 , 20 , 15 , 18)
sum(tpl) = 10 + 20 + 15 + 18 = 63
'''
def  avg(*a):
	'''
	Write  code  to  return  average  of  arguments  passed  from  the  function  call  (single  line)
	'''
	return sum(a)/len(a)
# End  of  the  function
print(avg(10 , 20 , 15 , 18))  #  (10 + 20 + 15 + 18) / 4
print(avg(25 , 10.8 , True)) # (25 , 10.8 , True) / 3
print(avg(10.8 , 20.6 , 15.2 , 14.9 , 9.8)) # (10.8 , 20.6 , 15.2 , 14.9 , 9.8)/5
print(avg()) # ERROR 0/0
print(avg(25)) # 25 / 1
print(avg(3 + 4j , 5 + 6j)) # (3 + 4j , 5 + 6j)/2
tpl = (10 , 20 , 15 , 18)
print(avg(tpl)) # ERROR tuple not accepted

'''
Write  a  function  to  concatenate  strings  passed  to  the  function ? (Home  work)
1) tpl = ('Hyd' , 'is' , 'green' , 'city')
    ' ' . join(tpl) = 'Hyd  is  green city'
	
2) tpl = (1 , 2 , 3)
    '' . join(tpl)  raises  error
'''
def  concat(*a):
	'''
	Write  code  to  return  join  of  all  the  strings  passed  to  the  function  (1  line)
	'''
	return ' '.join(a)
# End   of  the   function
print(concat('Sankar', 'Dayal', 'Sarma'))  # Sankar Dayal Sarma
print(concat('Hyd', 'Is', 'Green', 'City')) # Hyd Is Green City
print(concat('Python', 'Is', 'A', 'Great', 'Language')) # Python Is A Great Language
print(concat()) # ' '
print(concat('Python')) # Python 
print(concat(1, 2, 3)) # ERROR int can't join together

# Find  outputs (Home  work)
def    f1(*a , b):
	print(F'a  :  {a}   \t   b  :  {b}')
# End  of  the  function
f1(10 , 20 , 30 , b = 40) # a : (10, 20, 30) <tab> b : 40
f1(50 , b = 60) # a : (50,) <tab> b : 60
f1(b = 70) # a : () <tab> b : 70
f1(b = 10 , a = (20 , 30 , 40)) # ERROR a should be only PA
f1(b = 10 , (20 , 30 , 40)) # KAPA
f1() # ERROR no default value for b
f1(10 , 20 , 30 , (10 , 20 , 30)) # a : (10, 20, 30) <tab> b : (10, 20, 30)
f1(10 , 20 , 30 , 40) # ERROR no value for b
f1(25) # ERROR no value for b
f1(10 , 20 , 30 , b = (10 , 20 , 30)) # a : (10, 20, 30) <tab> b : (10, 20, 30)

#Find  outputs (Home  work)
def   f1(a , *b , c):
        print(F'a  :  {a}  \t  b  :  {b}  \t  c  :  {c}')
# End  of  the  function
f1(10 , 20 , 30 , 40 , c = 50) # a : 10 <tab> b : (20, 30, 40) <tab> c : 50
f1(60 , 70 , c = 80) # a : 60 <tab> b : (70,) <tab> c : 80
f1(90 , c = 100) # a : 90 <tab> b : () <tab> c :  100
f1(a = 1 , 2 , c = 3) # KAPA ERROR
f1(1 , 2 , 3) # ERROR no value for c
f1(a = 1 , b = 2 , c = 3) # ERROR cannot use KA for var-arg func
f1(a = 25 , 100 , 200 , 300 , c = 35) # KAPA ERROR 

# Which  of  the  following  are  valid  ?  (Home  work)
def   f1(*a , *b): # Invalid becoz there should be only var-arg func
        pass
def  f2(*a , b): # Valid
        pass
def  f3(a , *b): # valid
        pass
def  f4(a , b): # valid
        pass
def    f5(a , *b , c): # valid
        pass
def   f6( * , a , *b , c): # Invalid after statr all should be default but var-arg can't be default value
       pass
def   f7(a , *b , c ,  /): # Invalid c should be after c if c is PA only then var-arg takes it value
       pass

# Find  outputs  (Home  work)
def  f1(*a):
	print(a)
	print(type(a))
	for  x  in  a:
		print(x)
		print(type(x))
# End  of  the  function
f1([10 , 20] , {30 , 40} , (50 , 60)) 
'''
([10 , 20] , {30 , 40} , (50 , 60))
<class 'tuple'>
[10, 20]
<class 'list'>
{30, 40} 
<class 'set'>
(50, 60)
<class 'tuple'>
'''

# Variable  number  of  keyword  arguments  demo  program
def   disp(**a):
	print('Results')
	print(type(a))
	print(a)
	print()
# End  of  the  function
disp(RollNo = 10 , StudName = 'Rama  Rao') 
disp(EmpNo = 25 , EmpName = 'Sita' , Salary = 10000.0)
disp(AcNo = 30 , CustName = 'Kiran' , Balance = 20000.0 , Gender = 'm')
disp()
"""
Results
<class 'dict'> 
{ 'RollNo' : 10,  'StudName' : 'Rama  Rao'}

Results
<class 'dict'> 
{ 'EmpNo' : 25 , 'EmpName' : 'Sita' , 'Salary' : 10000.0}

Results
<class 'dict'> 
{ 'AcNo' : 30 , 'CustName' : 'Kiran' , 'Balance' : 20000.0 , 'Gender' : 'm'}

Results
<class 'dict'>
{}

"""

# Find  outputs  (Home  work)
def  f1(**a):
	print('Results')
	for  k , v   in   a . items():
		print(k , v , sep = ' ... ')
# End  of  the  function
f1(Empno = 25 , Empname = 'Rama  Rao' , Salary = 10000.0 , Gender = 'm')
f1() # nothing not iterable 
"""
Results
Empno...25
Empname...Rama Rao
Salary...10000.0
Gender...m
"""

# Find  outputs (Home  work)
def   f1(*a):
	print(type(a))
	print(a)
def   f2(**a):
	print(type(a))
	print(a)
# End  of  the  function
f1(25 , 10.8 , 'Hyd' , True) # <class 'tuple'> <> (25 , 10.8 , 'Hyd' , True)
print()
f2(EmpNum = 25 , EmpName =  'Sita' , Salary = 10000.0) # <class 'dict'> <> {'EmpNum' : 25 , 'EmpName' :  'Sita' , 'Salary' : 10000.0}

#  Find  outputs (Home work)
def   f1(empno , ename , sal):
	print(F'Emp  Number  :  {empno}  \t  Emp  Name  :  {ename}  \t  Salary  :	{sal}')
def   f2(**a):
	print(a)
# End  of  the  function 
f1(empno = 25 , ename = 'Sita' , sal = 10000.0)
f1(eno = 25 , empname = 'Sita' , salary = 10000.0)   # ERROR cause emno is not there in f1()
f2(empno = 25 , ename = 'Sita' , sal = 10000.0)
f2(eno = 25 , empname = 'Sita' , salary = 10000.0)
"""
Emp Number : 25 <tab> Emp Name : Sita <tab> Salary : 10000.0
{'empno' : 25 , 'ename' : 'Sita' , 'sal' : 10000.0}
{'eno' = 25 , 'empname' = 'Sita' , 'salary' = 10000.0}
"""

# Find  outputs   (Home  work)
def    f1(a ,  *b , **c):
	print(a)
	if   b:
		print(b)
	if  c:
		print(c)
# End  of  the  function
f1(25) # 25 <> 
print()
f1('Hyd' , 10 , 20 , 30) # Hyd <> (10, 20, 30)
print()
f1(10.8 , 25 , 'Hyd' , True , EmpNo = 12 , EmpName = 'Rama  Rao' , Salary = 10000.0)
# 10.8 <> (25 , 'Hyd' , True) <> {'EmpNo' : 12 , 'EmpName' : 'Rama  Rao' , 'Salary' : 10000.0}

#Find  outputs (Home  work)
a = 10
def   f1():
	b = 40
	print('a : ' , a)
	print('b : ' , b)
	print('c : ' , c)
	print()
# End  of  f1()  function
b = 20 
def    f2():
	a = 50
	print('a : ' , a)
	print('b : ' , b)
	print('c : ' , c)
# End  of  f2()  function
c = 30
print('a : ' , a)
print('b : ' , b)
print('c : ' , c)
print()
a +=  1
b +=  1
c +=  1
f1() 
a +=  1
b +=  1
c +=  1
f2()
print('Bye')
"""
a :  10
b :  20
c :  30
a :  11
b :  40
c :  31
a :  50
b :  22
c :  32
"""

# Find  outputs (Home  work)
def   f1():
	a = 20
	print(a)
	a += 1
#End  of  the  function
a = 10
print(a) # 10
a += 1 # 11
f1() # 20 
print(a) # 11

# Find  outputs  (Home  work)
def   f1():
	a = 20
	print(a)
	dict = globals()
	print(dict['a'])
	a = 30
	dict['a'] = 40
#  End  of  f1()  function
a = 10
print(a) # 10
a += 1 # 11
f1() # 20 <> 11 
print(a) # 40

# Find  outputs (Home  work)
x = 10
def   f1():
	print(x)
	print(globals()['x'])
# end of the function
f1() # 10 <> 10

# Find  outputs (Home  work)
def  f1():
	x = 20
	print(x)
	print(globals()['x'])
# End  of  the  function
f1() # 20 <> ERROR no object x in global

# Find outputs (Home  work)
def  f1():
	a = 40
	b = 50
	c = 60
	print(a , b , c)
	dict = globals()
	print(dict['a'] , dict['b'] , dict['c'])
	dict['a'] = 100
	dict['b'] = 200
	dict['c'] = 300
def  f2():
	print(a , b , c)
# End  of  f2  function
a = 10
b = 20
c = 30
f1() # 40 50 60 <> ERROR there are no gloabal a, b, c 
f2() # 100 200 300

# global  keyword  demo  program (Home  work)
def    f1():
	x = 20
	print(x)
def   f2():
	global  x
	x = 30
	print(x)
	x += 1
def   f3():
	global  y
	y = 40
	print(y)
	y += 1
def   f4():
	x = 50
	global   x
#  End  of  the  functions
x = 10
print(x) # 10
x += 1 # 11
f1() # 20
print(x) # 11
f2() # 30 
print(x) # 31
x += 1 # 32
f3() # 40
print(y) # 41
f4() # ERROR cause global should be above assigning
print(x) # 32

# Find outputs (Home  work)
def  f1():
	global  a
	a = 20
	print(a)
	print(globals()['a'])
	a = 30
# End of the function
a = 10
print(a) # 10
f1() # 20 <> 20
print(a) # 30

# Find  outputs(Home  work)
def  f1():
	global  a
	print(a)
	a = 10
	print(globals()['a'])
	a = 20
	print(a)
	a = 30
def  f2():
	print(a)
# End  of   f2   function
f1() # ERROR a is not defined <> 10 <> 20 
f2() # 30
print(a) # 30

# Find outputs (Home  work)
def  f1():
	global   a
	a = 10
	print(a)
	a = 20
def  f2():
	global  a
	print(a)
	a = 30
def  f3():
	print(a)
	globals()['a'] = 40
# End  of  the  function
f1() # 10 
f2() # 20
f3() # 30
print(a) # 40

# Find outputs (Home  work)
def  f1():
	global   a
	a = 10
	print(a)
	a = 20
def  f2():
	print(a)
	a = 30
	print(a)
def  f3():
	print(a)
	globals()['a'] = 40
# End  of  the  function
f1() # 10 
f2() # 20 <> 30
f3() # 20 
print(a) # 40

#  Find  outputs (Home  work)
def  f1():
        a = 10
        global  a
        print(a)
        global  b
        b = 20
# End  of  f1()  function
f1() # ERROR global should be above assign a 
print(a) # Not defined a 
print(b) # 20 

# Find outputs (Home  work)
def  f1():
        global  a
        print(a)
        a += 1
def  f2():
        global  a
        print(a)
        a += 1
# End  of  the  function
a = 10
print(a) # 10
a += 1 # 11
f1() # 11
print(a) # 12
a += 1 # 13
f2() # 13
print(a) # 14

# Find  outputs (Home  work)
def   f1():
	a = 20
	print(a)
def  f2():
	print(a)
	a += 1
# End of the function
a = 10
print(a) # 10
f1() # 20
a += 1 # 11
f2() # 11
print(a) # 11

# Find outputs (Home  work)
def  f1():
	a = 20
	global   a
	print(a)
	print(globals()['a'])
	a = 30
	globals()['a'] = 40
#  End  of  f1()   function
a = 10
print(a) # 10
a += 1 # 11
f1() # ERROR global should be above assign a <> 20 <> 11 
print(a) # 40

#  Find   outputs
def   f1():
	x = x + 5
# End  of  f1  function
def  f2():
	x = globals()['x'] + 5
	print(x)
# End of f2  function
x = 10 
f1() # Nothing printed
f2() # 15
print(x) # 15