'''
Repeat  prog5a  such  that  methods  are  called  in  a  different  way

1) What  are  the  two  ways  to  call  a  method ?  --->  object . method()  and  classname . method(object)

2) Import  triangle  class  defined  in  prog5a  but  do  not  define  triangle  class  again
'''

from Class import triangle
'''
How  to  create  triangle  object
How  to  call  get()  method  in  another  way
How  to  call  test()  method  in  another  way
print('Area : ',  How  to  call  area()  method  in  another  way)
print('Perimeter: ',  How  to  call  peri()  method  in  another  way)
'''

a = triangle()
a.get()
a.test()
print('Area :', a.area())
print('Perimeter :', a.peri())

#  Find  outputs  (Home  work)
class   c1:
	def  m1(self):
		x = 10
		self . x = 20
		print(x)
		print(self . x)
		x += 5
		self . x += 7
	def   m2(self):
		print(x)
		print(self . x)
		self . x += 6
# End  of  the  class
a = c1()
a . m1()
a . m2()
print(a . x) # 10
print(self . x) # ERROR cause inplace of self there should be a 
print(x) # ERROR cause there is no global x variable

'''  (Home  work)
Write  a  program  to  add  two  objects  where  each  object  has  three  values  and
store  results  in  third  object

1st  object   --->  x = 10 , y = 20 , z = 30

2nd  object --->  x = 40 , y = 50 , z = 60

3rd  object  --->  x = 10 + 40 = 50 , y = 20 + 50 = 70 , z = 30 + 60 = 90
'''
class  Test:
	def   get(self):
		"""
		How  to  read  inputs  into  variables  x , y  and  z  
		"""
		self.x = eval(input("Enter 1st value : "))
		self.y = eval(input("Enter 2nd value : "))
		self.z = eval(input("Enter 3rd value : "))
	def   add(self , m , n):
		"""
		How  to  add  objects  m  and  n  and  store  results  in  object 
		"""
		self.x = m.x + n.x
		self.y = m.y + n.y
		self.z = m.z + n.z
	def  disp(self):
		"""
		How  to  print  object  
		"""
		print(f'x : {self.x}')
		print(f'y : {self.y}')
		print(f'z : {self.z}')
# End  of  the  class
a = Test() # How  to  create  three  Test  class  objects  a , b  and  c
b = Test()
c = Test()
print('First  Object')
a.get() # How  to  read  inputs  into  object  'a'
print('Second  Object')
b.get() # How  to  read  inputs  into  object  'b'
c.add(a, b) # How  to  add  objects  a  and  b  and  store  results in  object  'c'
print('Addition  results')
c.disp() # How  to  print  object  'c'

# Find  outputs  (Home  work)
class   c1:
	def   m1(self):
		print(id(self))
# End  of  the  class
a = c1() 
print(id(a)) # Address of a
a . m1()  # id of a
b = c1()  
print(id(b)) # id of b
b . m1() # same id of b
c = c1()  
print(id(c)) # id of c 
c . m1() # same id of c