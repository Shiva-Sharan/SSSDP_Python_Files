def factorial(n):
     result = 1
     for  i in range(1, n+1):
          result *= i
     return result
if __name__ == '__main__':
     n = int(input('Enter the factorial : '))
     factorial(n)


def ncr(n, r):
     c = factorial(n) / (factorial(r) * factorial(n-r))
     return c
def npr(n, r):
     p = factorial(n) /  factorial(n-r)
     return p

if __name__ == '__main__':
     n = int(input('Enter the total number : '))
     r = int(input('Enter the range : '))
     print(f'{n}c{r} : {ncr(n,r)}')
     print(f'{n}p{r} : {npr(n,r)}')

def  table(number):
	'''
    How  to  print  first  10  rows  of  table 
    '''
	for i in range(1, 10+1):
		print(f'{number} * {i} = {number*i}')
# End  of  the  function
if __name__ == '__main__':
     n = int(input('Enter the table you want : ')) # How  to  read  table  number
     table(n) # How  to  print  the  table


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
if __name__ == '__main__':
     a = Student() # How  to  create  Student  class  object
     a.get() # How  to  read  inputs  into  object
     a.compute() # How  to  store  results  in  object
     a.disp() # How  to  print  object  with  disp()  method
     print(a.__str__()) # How  to  print  object  with  __str__()  method