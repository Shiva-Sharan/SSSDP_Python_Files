'''
Modify  following   program  with  walrus  operator
Hint:  Combine  lines  6  and   8  to a  single  line  with   walrus  operator
'''
sum =  ctr = 0
while  True:
	try:
		x = eval(input('Enter input  (ctrl + z  to  stop)  :  '))  
		sum += x 
		ctr +=1  
	except  EOFError:
		try:
			print('Average : ' , sum / ctr)  
			exit()
		except  ZeroDivisionError:
			print('Enter  at  least  one  input')
	except  NameError , TypeError:
		print('Input  cannot  be  string')

# return  statement  demo  program
def  f1():
	print('f1  function')
	return  25  
	print('Hello') 
# End  of  the  function
print('Begin') 
x =  f1() 
print(x) 
print('End')
'''
Begin
f1 function
25
End
'''

# Find outputs  (Home  work)
def   f1():
	print('Hyd')
	print('Sec')
	print('Cyb')
# End  of  the  function
print('Begin') 
x = f1()  
print(x) 
print(type(x))  
print('End')
'''
Begin
Hyd
Sec
Cyb
None
<class 'NoneType'>
End
'''

# Find  outputs  (Home  work)
def  f1():
	return   10 , 20 , 30
# End  of  the  function
x = f1()
print(x)
print(type(x))
a , b , c =  f1()   
print(a)
print(b)
print(c)
print('for  loop')
for  x   in   f1():
	print(x)
'''
(10,20,30)
<class 'int'>
10
20
30
for loop
10
20
30
'''

# Find  outputs
def    f1():
	return  10
	return  20
	return  30
# End  of  the  function
print('Begin')
x = f1()  
print(x)
print('End')
return   100
'''
Begin
10
End
Error
'''

# Find  outputs
f1() 
def   f1():
        print('Hello')
print(f1())  
print(f1)
'''
Error no f1() is defined
Hello
None
<------
'''

# Find  outputs  (Home  work)
print('Hello')
def  f1():
        print('f1  function')
# End  of  the  function
print('Hi')
print(f1())
print(f1)
print('Bye')
'''
Hello
Hi
f1 function
prints hexa decimal value
Bye
'''

#  Find  outputs
def    f1():
        print('Hyd')
        print('Sec')
        print('Cyb')
# End  of  the  function
print('Begin')
print(type(f1))
print(id(f1))
print('End')
'''
Begin
<class 'function'>
id of function
End
'''

# This  is  not  a  home  work
# Can  function  of  a  program  be  called  from  a  different  program ?
def  f1():
	print('Function  of  prog7a')



'''
py  prog7a.py
What  are  the  outputs ?  ---> No  outputs  becoz  function  f1()  is  not  called
'''

# Find  outputs
def   f1():
	print('Function  of  prog7b')
#How  to  call  function  f1()   of  prog7a
#How  to  call  function  f1()   of  prog7b (i.e. current  program)
import prog7a as p
p.f1()
f1()

# Find  outputs
import prog7a
#How  to  import  function  f1()  from  prog7a 
def   f1():
	print('Function  of  prog7c')
#How  to  call  function  f1()   of  prog7a
#How  to  call  function  f1()   of  prog7c (i.e. current  program)
prog7a.f1()
f1()

# Find  outputs
def  f1():
		print('f1  Function')
		f2() # ERROR
f2()		# ERROR cause no f2 function
def  f2():
		print('f2  function')
f1() # 

#  Find  outputs (Home  work)
def   add(a , b):
        return  a + b
#End  of  the  function
print(add(10 , 20))  #  30
print(add('Hyder' , 'abad')) # Hyderabad
print(add(10.8 , 20.6)) # 30.4
print(add(True , False)) # 1
print(add(3 + 4j , 5 + 6j)) # 8 + 10j
print(add(25 , 10.8)) # 35.8
print(add([25 , 10.8 , 'Hyd'] , [True , None , 3+4j , 'Sec'])) # [25 , 10.8 , 'Hyd', True , None , 3+4j , 'Sec']
print(add(10 , '20')) # ERROR

# Find  outputs (Home  work)
def  f1():
	print('No-argument  function')
def  f1(x):
	print('Single  argument  function  : ' , x)
def  f1(x , y):
	print('Two  argument  function : ' , x , y)
def  f1(x , y , z):
	print('Three  argument  function : ' , x , y , z)
f1(10 , 20 , 30)
#f1(40 , 50)  
#f1(60)  
#f1()
# Three  argument  function : 10 20 30
# need 3 arg
# ERROR Less args
# ERROR 

# Modify  following  program  such  that  every  function  should  be  executed
def  f1():
	print('No-argument  function')
f1()
def  f1(x):
	print('Single  argument  function  : ' , x)
f1(2)
def  f1(x , y):
	print('Two  argument  function : ' , x , y)
f1(3,4)
def  f1(x , y , z):
	print('Three  argument  function : ' , x , y , z)
f1(3,5,6)

# Find  outputs  (Home  work)
def   disp(empno , ename , sal):
        print(F'Emp  Number  :  {empno} \t  Emp Name  :  {ename} \t  Salary  :  {sal}')
# End  of  the  function
disp(25 , 'Rama  Rao' , 10000.0) # Emp  Number  : 25    Emp Name  :  Rama Roa   Salary  :  10000.0
disp('Sita' , 20000.0 , 35)

'''
def   f1():
	write  logic
Read  inputs
Call  the  function
print  the  results
'''

'''
Write   a  function  to  test  a  number  is  prime  (or)  not.
1) What  is  a  prime  number ?  --->  A  number  without  divisors  except  1  and  itself

2) Let  input  be  25
    What  is  the  range  of  divisors ? --->  i = 2 , 3 , 4 , 5 , 6 , .... 12

3) Let  input   be  11
    What  is   the  range  of  divisors ? ---> i = 2 , 3 , 4 , 5 

4) What  should  be  done  when  'i'  is  not  a  divisor  of  input  number ?  ---> Move  to  the  next  element  of  range  object

5) What  should  be  done  if  'i'  is  a  divisor  of  input  number ?  --->  return   False

6) What  should  be  done  if  there  are  no  divisiors  to  input  number  ? --->  return  True  outside  the  loop
'''
#	return  True  when  'n'  is  prime  number  and  False  otherwise
'''
1) prime(25)  --->  
    How  many  times  is  for  loop  executed ?  --->  

2) prime(11) --->  
    How  many  times  is  for  loop  executed ?  ---> 

3) prime(2) ---> 
    How  many  times  is  for  loop  executed ?  ---> 

4) prime(49) --->  
    How  many  times  is  for  loop  executed ?  --->
'''
def prime(n):
    for i in range(2, (n//2)+1):
        if n % i == 0:
            return False
    return True


try:
    n = int(input('Enter any +ve integer : '))
    if prime(n):
        print('Prime  number')
    else:
        print('Composite  number')
except :
    print('Invalid Input')
#How  to  read  an  integer  number
#if  input  is  invalid:
#	print('Invalid  input')
#elif  'n'  is  prime  number:
#	print('Prime  number')
#else:
#	print('Composite  number')