#  Find  outputs (Home  work)
class  Date:
	pass
# End of the class
a =  Date()
a . dd = 15
a . mm = 8
a . yy = 1947
print(a) # Type and address of a



#  Object  'a'  --->

#  Find  outputs (Home  work)
class   c1:
	def  __str__(self):
			return  '25'
class   c2:
	def  __str__(self):
			return   35
class   c3:
	def  __str__(self):
			print('Hyd')
class   c4:
	def  __str__(self , x):
			return   F'{x}'
#end of the class
a = c1()
b = c2()
c = c3()
d = c4()
print(a) # 25
#print(b) # ERROR cause 35 is a int
#print(c) # ERROR casue it should return string but eturn statement
#print(d) # ERROR need args
print(b . __str__()) # 35
print(c . __str__()) # Hyd and None
print(d . __str__(50)) # 50

# Find  outputs  (Home  work)
class  date:
	def   disp(self):
		print('dd : ' , self . dd)
		print('mm : ' , self . mm)
		print('yy : ' , self . yy)
	def  __str__(self):
		return  F'{self . dd}-{self . mm}-{self . yy}'		
#end of the class
a = date()
a . dd = 15
a . mm = 8
a . yy = 1947
a . disp()
print(a)  #  15-8-1947
print(a . __str__()) # 15-8-1947
print(a . __dict__) # {}

'''
Write  a  program  to  determine  total , average  and  grade  of  a  student
Inputs  are  Roll Number , Stud  Name , Marks  of  3  subjects  and  Gender
'''
class   Student:
	def   get(self):
		"""
		How  to  read  roll  number  
		How  to  read  student  name  
		How  to  read  gender  
		How  to  read  marks  of  3  subjects
		"""
		self.roll = eval(input('Enter roll number : '))
		self.name = input('Enter student name : ')
		self.gender = input('Enter gender (m/f) : ')
		self.sub1 = eval(input('Enter marks of subject 1 : '))
		self.sub2 = eval(input('Enter marks of subject 2 : '))
		self.sub3 = eval(input('Enter marks of subject 3 : '))
	def   compute(self):
		"""
		How  to  calculate  total  marks
		How  to  calculate  average  marks
		"""
		self.total = self.sub1 + self.sub2 + self.sub3
		self.avg = round(self.total / 3, 2)
		if  self.sub1 < 40 or self.sub2 < 40 or self.sub3 < 40:  # At  least  one  subject  is  below  40
			"""
			How  to  initilaize  grade  to  'Fail'
			"""
			self.grade = 'Fail'
		elif  self.avg >= 70: # average  is  above  >= 70%
			"""
			How  to  initilaize  grade  to  'Distinction'
			"""
			self.grade = 'Distinction'
		elif  self.avg >= 60: # average  is  above  >= 60%:
			"""
			How  to  initilaize  grade  to  'First  class'
			"""
			self.grade = 'First class'
		elif self.avg >= 50: # average  is  above  >= 50%:
			"""
			How  to  initilaize  grade  to  'Second  class'
			"""
			self.grade = 'Second class'
		else:
			"""
			How  to  initilaize  grade  to  'Third  class'
			"""
			self.grade = 'Third class'
	def  disp(self):
		print('Roll  Number  :  ' ,   self.roll)
		print('Student  Name  :  ' , self.name)
		print('Gender  :  ' ,  self.gender)
		print('Total  Marks  :  ' , self.total)
		print('Average  :  ' , self.avg)
		print('Grade  :  ' , self.grade)
	def   __str__(self):
		return 	F'{self.roll}\t{self.name}\t{self.gender}\t{self.total}\t{self.avg}\t{self.grade}' # All  the   values  of  object  in  the  form  of  string
#End  of  the  class
a = Student() # How  to  create  Student  class  object
a.get() # How  to  read  inputs  into  object
a.compute() # How  to  store  results  in  object
a.disp() # How  to  print  object  with  disp()  method
print(a.__str__()) # How  to  print  object  with  __str__()  method