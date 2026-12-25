# Identify  error  (Home work)
class   c1:
	def  m1(self):
		pass
class   c2:
        pass
class   c3: # There is no pass in this so there will be an error

# Find  outputs  (Home  work)
class   c1:
	pass
# End  of  the  class
a = c1()
print(id(a)) # Address of a 
print(type(a)) # <class '__main__.c1'>
print(a . __dict__) # dictionary representation 
print(a) # Type and address of a 
del  a
print(a) # ERROR cause there is no object 'a'

#  Find  outputs  (Home  work)
def   m1():
		print('Function')
class   c1:
	def   m1(self):
		print('1st  method')
	def   m1(self):
		print('2nd  method')
	def   m1(self):
		print('3rd  method')
# End  of  class  c1
a = c1()
a . m1() # 1st method
m1() # Function

#  Find  outputs  (Home  work)
class   c1:
	def   m1(self):
		print('No  argument  method')
	def   m1(self , x):
		print('Single  argument  method : ' , x)
	def   m1(self , x , y):
		print('Two  argument  method : ' , x , y)
# End  of  class  c1
a = c1()
a . m1(10 , 20) # Two  argument  method : 10 20
a . m1(30) # ERROR needed 2 but given 1
a . m1() # ERROR needed 2 args but given 1

#  Find  outputs  (Home  work)
class   c1:
	def   m1(self):
		print('No  argument  method')
	def   m1(self , x):
		print('Single  argument  method : ' , x)
	def   m1(self , x = 1  , y = 2):
		print('Two  argument  method : ' , x , y)
# End  of  class  c1
a = c1()
a . m1(10 , 20) # Two  argument  method : 10 20 
a . m1(30) # Two  argument  method : 20 2
a . m1() # Two  argument  method : 1 2 

# Find  outputs  (Home  work)
class   c1:
	def   m1(self):
		print('Method  of  first  c1  class')
class   c1:
	def   m1(self):
		print('Method  of  second  c1  class')
class   c1:
	def   m1(self):
		print('Method  of  third  c1  class')
a = c1()
a . m1() # Method of third c1 class

# Find  outputs  (Home  work)
class   c1:
	def   m1(self):
		print('Method  of  first  c1  class')
class   c1:
	def   m1(self):
		print('Method  of  second  c1  class')
class   c1:
	pass
a = c1()
a . m1() # ERROR there no m1 method in last class c1

#  Find  outputs (Home  work)
class  c1:
        pass
# End  of  class
a = c1()
print(a . __dict__) # {}
a . x = 10
print(a . __dict__) # {x : 10}
a . y = 20
print(a . __dict__) # {x : 10, y : 20}
a . x = 30
print(a . __dict__) # {x : 30, y : 20}
a . y = 40
print(a . __dict__) # {x : 30, y : 40}
del  a . x
print(a . __dict__) # {y : 40}
del  a . y
print(a . __dict__) # {}
del   a
print(a . __dict__) # ERROR cause there is no object a

'''  (Home  work)
Write  a  program  to  determine  area  and  perimeter  of  triangle  and  represent  triangle  by  an  object

1) What  is  the  area  of  triangle ?  ---> sqrt(s * (s - a) * (s - b) * (s - c))

2) What  is  the  formula  for  's' ?  ---> (a + b + c) / 2

3) What  is  the  perimeter  of  triangle ?  ---> a + b + c
'''
import  math
class  triangle:
	def  get(self):
		"""
		How  to  read  three  sides  into  object 
		"""
		self.side1 =  eval(input('Enter the 1st side : '))
		self.side2 =  eval(input('Enter the 2nd side : '))
		self.side3 =  eval(input('Enter the 3rd side : '))

	def  test(self):
		"""
		if  sum  of  every  2  sides  >=  3rd  side:
				Do  nothing
		 else:
				print('Not  a  triangle')
				How  to  stop  execution
		"""
		if self.side1 + self.side2 >= self.side3 and self.side2 + self.side3 >= self.side1 and self.side1 + self.side3 >= self.side2:
			print('Valid triangle')
		else:
			print('Not a triangle')
			exit()

	def  area(self):
		"""
		return   area  of  triangle
		"""
		s = (self.side1 + self.side2 + self.side3)/2
		a = s * (s - self.side1) * (s - self.side2) * (s - self.side3)
		return f'{math.sqrt(a):.2f}'
	
	def  peri(self):
		"""
		return  perimeter  of  triangle
		"""
		return self.side1 + self.side2 + self.side3

# End of the class
a = triangle()  # How  to  create  triangle  class  object
a.get() # How  to  read  inputs  into  object
a.test() # How  to  test  whether  inputs  are  valid
print('Area : ',   a.area())
print('Perimeter : ',  a.peri())