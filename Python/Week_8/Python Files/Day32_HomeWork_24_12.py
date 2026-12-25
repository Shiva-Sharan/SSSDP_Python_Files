# What  are  the  outputs  if  inputs  are  25 , Rama  Rao ,  male , 52 , 48 , 55   (Home  work)
from  prog9a  import  student
s = student()
print(s . __dict__) # {}
s . get()
print(s . __dict__) # {'roll' : 25, 'name' : 'Rama Rao', 'gender' : m, 'sub1' : 52, 'sub2' : 48, 'sub3' : 55} 
s . compute()
print(s . __dict__) 
# {'roll' : 25, 'name' : 'Rama Rao', 'gender' : m, 'sub1' : 52, 'sub2' : 48, 'sub3' : 55, 'total' : 155, 'avg' : 51.66}

'''
Repeat  student  program  for  'n'  students

1) import  student  class  defined in  prog9a  but  do  not  rewrite

2) Use  list  of  objects
'''
# from  prog9a  import  student
# How  to  read  number  of  students  into   variable  'n'
# How  to  store  'n'  student  class  objects   in  list  'a'
# How  to   read  each  student  data  into   the  object  held  by  the  list
# How  to   store  results  in   each  object  held  by  the  list
# How  to   print  each  object  held  by  the  list
from Class import Student 
n = int(input('Enter the number of students marks to enter : '))
a = []
for i in range(n):
    s = Student()
    s.get()
    s.compute()
    a.append([s.roll, s.name, s.gender, s.total, s.avg, s.grade])
for x in a:
    for j in range(len(x)):
        print(x[j], end = '\t')
    print()


'''
Write  a  program  to  add , subtract , multiply  and  divide  two  rational  numbers

1) 1st  rational  number  --->  2 / 3
    2nd  rational  number  --->   5 / 9
    What  is  the  sum  ?  --->  2 / 3 + 5 / 9 =  (18 + 15) / 27 = 33 / 27 = 11 / 9
    What  is  the  difference  ?  ---> 2 / 3 - 5 / 9 = (18 - 15) / 27 = 3 / 27 = 1 / 9
    What  is  the  product  ?  ---> 2 / 3 * 5 / 9 = 10 / 27  = 10 / 27
    What  is   the  division  ?  ---> 2 / 3 /  5 / 9 = 2 / 3 * 9 / 5 = 18 / 15 = 6 / 5  --->  Succesful  division

2) 1st  rational  number  --->  2 / 3
    2nd  rational  number  --->   0 / 9
    What  is  the  sum  ?  ---> 2 / 3 + 0 / 9 = (18 + 0) / 27 = 18 / 27 = 2 / 3
    What  is  the  difference  ?  ---> 2 / 3 - 0 / 9 = (18 - 0) / 27 = 18 / 27 = 2 / 3
    What  is  the  product  ?  ---> 2 / 3 * 0 / 9 = 0 / 27  =  0 /  27  ---> 
															Simplification  is  not  needed  becoz  numerator  is  0
    What  is   the  division  ?  ---> 2 / 3 /  0 / 9 = 2 / 3 * 9 / 0 = 18 / 0  ---> Division  is  not   permitted

3) When  is  simplification  needed ?  ---> When  numerator  is  non-zero
'''
import  math as m
class  Rat:
	def  get(self):
		'''
		How  to  read  numerator  
		How  to  read  denominator 
		How  to  call  test()  method
		'''
		self.nume = int(input('Enter the Numerator :'))
		self.denom = int(input('Enter the Denominator : '))
		self.test()
	def  test(self):
		"""
		Ask  user  to  reenter  denom  when  denom  is  zero
		"""
		while self.denom <= 0:
			self.denom = int(input('Enter the Denominator : '))
	def    __str__(self):
		"""
		return  values  of  object  in  the  form  of  rational  number  such   as  '2 / 3'
		"""
		s = self.simplify()
		return s
	def   add(self , a , b):
		"""
		How  to  add  objects  'a'  and  'b' and  store  results  in  object  
		How  to  simplify  object  
		"""
		self.nume1 = int(a[0]) * int(b[2]) + int(a[2]) * int(b[0])
		self.denom1 = int(a[2]) * int(b[2])
		s = self.simplify()
		return s

	'''
	c . add(a , b)
	object  a  --->  2 / 3
	object  b  --->  5 / 9
	object  c  --->  2 / 3 + 5 / 9 = (2 * 9 + 5 * 3) / (5 * 9) = 33 / 27 = 11 / 9
	'''
	def   sub(self , a , b):
		"""
		How  to  subtract  objects  'a'  and  'b' and  store  results  in  object 
		How  to  simplify  object  
		"""
		self.nume1 = int(a[0]) * int(b[2]) - int(a[2]) * int(b[0])
		self.denom1 = int(a[2]) * int(b[2])
		s = self.simplify()
		return s	
	'''
	d . sub(a , b)
	object  a  --->  2 / 3
	object  b  --->  5 / 9
	object  d  --->  2 / 3 - 5 / 9 = (2 * 9 - 5 * 3) / (5 * 9) = 3 / 27 = 1 / 9
	'''
	def   mul(self , a , b):
		"""
		How  to  multiply  objects  'a'  and  'b' and  store  results  in  object  
		How  to  simplify  object 
		"""
		self.nume1 = int(a[0]) * int(b[0])
		self.denom1 = int(a[2]) * int(b[2])
		s = self.simplify()
		return s
	'''
	e . mul(a , b)
	object  a  --->  2 / 3
	object  b  --->  5 / 9
	object  e  --->  2 / 3 * 5 / 9 = (2 * 5) / (3 * 9) = 10 / 27
	'''
	def    div(self , a , b):
		"""
		How  to  divide  objects  'a'  and  'b' and  store  results  in  object  
		How  to  simplify  object 
		"""
		self.nume1 = int(a[0]) * int(b[2])
		self.denom1 = int(a[2]) * int(b[0])
		s = self.simplify()
		return s
	'''
	f . div(a , b)
	object  a  --->  2 / 3
	object  b  --->  5 / 9
	object  f  --->  2 / 3 / 5 / 9 = 2 / 3 * 9 / 5 = (2 * 9) / (3 * 5) = 18 / 15 = 6 / 5
	'''
	def   simplify(self):
		"""
		How  to  find  gcd  of  numerator  and   denominator
		How  to  simplify  rational  number  in  object  self  i.e.  12 / 15  should  be  simplified  to  4 / 5
		"""
		g = m.gcd(int(self.nume1), int(self.denom1))
		self.nume1 = self.nume1 // g
		self.denom1 = self.denom1 // g
		return f'{self.nume1}/{self.denom1}'
	'''
	c . simplify()
	1)  12 / 15  --->  4 / 5
	2) 10 / 27   --->  10 / 27
	3) 0 / 27  --->   0 / 27
	'''
# End  of the class
# How  to  create  6  objects  a , b , c , d , e , f
a = Rat()
b = Rat()
c = Rat()
d = Rat()
e = Rat()
f = Rat()
# How  to  read  rational  number  into  object  'a'
a.get()
# How to  read  rational  number  into  object  'b'
b.get()
g = f'{a.nume}/{a.denom}'
h = f'{b.nume}/{b.denom}'
# How  to  add  rational  numbers  in  objects  a  and  b  and  store  results  in  object  'c'
c.add(g, h)
# How  to  subtract  rational  numbers  in  objects  a  and  b  and  store  results  in  object  'd'
d.sub(g, h)
# How  to multiply  rational  numbers  in  objects  a  and  b  and  store  results  in  object  'e'
e.mul(g, h)
if e.nume1 == 0:
	print('Cannot be simplified')
else:
	pass
# How  to  divide  rational  numbers  in  objects  a  and  b  and  store  results  in  object  'f'
f.div(g, h)
# How  to  print  object   'c'
if f.nume1 == 0:
	print('Cannot be simplified')
else:
	pass
# How  to  print  object   'd'
print(c)
print(d)
print(e)
print(f)
# How  to  print  object   'e'
# if  
# 	How  to  print  object  'f
# else:
# 	print('Division  is  not  permitted')


'''
Object  'a'  --->  

Object  'b'  --->  

Object  'c'  --->  

Object  'd'  --->  

Object  'e'  --->  

Object  'f'  --->  
'''

#  Find  outputs  (Home  work)
class   rat:
	def    m1():
		pass
# End  of  the  class
a = rat()
a . nr = 22
print(hasattr(a , 'nr')) # True
print(hasattr(a , 'dr')) # False
print(hasattr(a , 'm1')) # True
print(hasattr(a , 'm2')) # False
print(hasattr(rat , 'm1')) # True
print(hasattr(rat , 'm2')) # False
print(hasattr(rat , 'nr')) #False



# Object  'a'  --->

# Find  outputs  (Home  work)
class  Cat:
	def  talk(self):
		print('Meow Meow Meow ....')
class  Dog:
	def  bark(self):
		print('Bhow Bhow Bhow ....')
class  Goat:
	def  talk(self):
		print('Mehar  Mehar  Mehar  ....')
#end of the class
a = [Cat() , Dog() , Goat()]
for  x  in   a:
	if   hasattr(x , 'talk'): # True <> True 
		x . talk()
	else:
		x . bark() # Bhow Bhow Bhow

#  Find  outputs  (Home  work)
class    c1:
        pass
# End of the class
a = c1()
a . x = 10
varname = input('Enter  variable  name  to  be  added  to  object  :  ')   #  Assume  that  input  is  'y'
value = eval(input('Enter  value  of  the  variable  :  '))   #  Assume  that  input  is   20
setattr(a , varname , value) 
print(a . __dict__) # {x : 10, y : 20}
print(a . x) # 10
while  True:
	try:
		varname = input('Enter  variable  name  whose  value  is  to  be  retrieved  :  ')
									#  Assume  that  input  is  x  in  1st   iteration  ,  y  in   2nd   iteration  and  z  in  3rd  iteration
		print(getattr(a , varname)) # 10 20 3rd iteration error
	except:
		print(F'Invalid  variable   name   :  {varname}') # z
		break



#  Object   'a'   --->

'''
(Home  work)
Write  a  program  to  convert  a  dictionary  {'Empno' : 25 , 'Ename' : 'Rama  Rao' , 'Sal' : 10000.0}
to  Emp  class  object
i.e.  object  should  contain  empno = 25 , ename = 'Rama  Rao' , Sal = 10000.0

Hint:  Use  setattr()  and  getattr()  functions
'''
class  Emp:
        pass
#End  of  the  class
dict = {'Empno' : 25 , 'Ename' : 'Rama  Rao' , 'Sal' : 10000.0}
# How  to  convert  dictionary  to  object  'e'  with  for  loop
e = Emp()
for x in dict.items():
        setattr(e, x[0], x[1])
# How  to  print  object  'e'  with  for  loop
for y in e.__dict__:
        print(y, '=', getattr(e, y))