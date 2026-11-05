# Find  outputs (Home  work)
a = 0O6247
print(a) #prints 3239
print(type(a)) #prints <class 'int'>
print(id(a))  #prints location of object a 3239
b = 0o6247
print(id(b)) #prints location of 3239 same as a 
print(b) #prints 3239
c = 3239
print(c) #prints 3239
print(id(c)) #prints location same as a
print(0o9248) #ERROR 9 and 8 is not in octal

# Find  outputs  (Home  work)
a = 0XA7B9
print(a) #prints 42937
print(type(a)) #prints <class 'int'>
b = 0xBEEF
print(b) #prints 48,879
print(A7B9) #ERROR becoz not assigned any prefix
print('A7B9') #prints A7B9
print(0XBEER) #ERROR due to R is present 
print(0XHYD) #ERROR due to Y is present
print(0xA7G9B) #ERROR due to G is present 

# Find outputs (Home  work)
a = 9248
print(a) #prints 9248
print(type(a)) #prints <class 'int'>

#  Find  outputs  (Home  work)
a = "Rama Rao"
print(a) #prints Rama Rao
print(type(a)) #prints <class 'str'>
print(id(a)) #prints location of object Rama Rao
b = 'Hyd'
print(b) #prints Hyd
c = '''Hyd is green city.
Hyd is hitec city.
Hyd is beautiful city.'''
print(c) '''prints Hyd is green city. 	
				   Hyd is hitec city. 
				   Hyd is beautiful city.'''

# Index   demo  program  (Home  work)
a = 'Hyd'
print(How  to  print  'H'  of  object  'a') #by using slicing method ex: a[0]
print(How  to  print  'y'  of  object  'a') #by using slicing method ex: a[1]
print(How  to  print  'd'  of  object  'a') #by using slicing method ex: a[2]
print(a[3]) #ERROR out of index 
print(How  to  print  'd'  of  object  'a') #by using slicing method ex: a[-1]
print(How  to  print  'y'  of  object  'a') #by using slicing method ex: a[-2]
print(How  to  print  'H'  of  object  'a') #by using slicing method ex: a[-3]
print(a[-4]) #ERROR out of Range
print(a[0] ==  a[-3]) #returns True 
a[2] = 'c' #ERROR becoz a string is immutable
print(25[0]) #ERROR
print('25'[0]) # 2
print(True[1]) #ERROR due to bool can't use slice method
print('True'[1]) #returns r


#  Find  outputs  (Home work)
a = 'Hyd' 
print(a * 3) #prints HydHydHyd
print(a * 2) #prints HydHyd
print(a * 1) #prints Hyd
print(a * 0) #prints empty string
print(a * -1) #prints empty string
print(25 * 3) #prints 75
print('25' * 3) #prints 252525
print('25' * 4.0) #ERROR due to 4.0 is float
print(3 * 'Hyd') #prints HydHydHyd
print('25' * True) #prints 25


'''
Tricky  program

Find  outputs  (Home work)
'''
a = 'Hyd'
print(a , id(a)) #prints Hyd 1000
a = a * 3  #  Is  it  valid #Yes valid, becoz it has object HydHydHyd
print(a , id(a)) #returns HydHydHyd 2000


# len()  function  (Home  work)
print(len('Hyd')) #prints 3
print(len('Rama Rao')) #prints 8
print(len('9247')) #prints 4
print(len('')) #prints 0
print(len(' ')) #prints 1
print(len(689)) ##ERROR becoz it is an integer


# Find  outputs  (Home  work)
a = """"Hyd"""
print(a) #prints "Hyd
print(len(a)) #prints 4
print(a[0]) #prints "
print("""Hyd"""")   #ERROR only first extras are considered
b = """Hyd""" 
print(b) #prints Hyd
print(len(b)) #prints 3


# Find  outputs
a = 'Sankar Dayal Sarma'
print(a[7 : 12]) # a[7 : 12 : 1] --->  String  from  indexes  7  to 11 in  steps  of  1  i.e. Dayal
print(a[7 : ]) # a[7 : 18 : 1]  --->  String  from  indexes  7  to  17  in  steps  of  1  i.e. Dayal sarma
print(a[ : 6]) # a[0 : 6 : 1]  --->  String  from  indexes  0  to  5  in  steps  of  1  i.e. Sankar 
print(a[ : ])  #  a[0 : 18 : 1]  --->  String  from  indexes  0  to  17  in  steps  of  1  i.e. Sankar Dayal Sarma
print(a[:  : ])  # a[0 : 18 : 1] ---> String  from  indexes  0  to  17  in  steps  of  1  i.e. Sankar Dayal Sarma
print(a[1 : 10 : 2]) # ---> String  from  indexes  1  to  9  in  steps  of  2  i.e. akrDylSra
print(a[0 : : 2]) # a[0 : 18 : 2] ---> String  from  indexes  0  to  17  in  steps  of  2  i.e. Sna aa ama
print(a[1 : : 2]) # a[1 : 18 : 2] ---> String  from  indexes  0  to  17  in  steps  of  1  i.e. akeDylSra
print(a[-5 : -1]) # a[-5 : -1 : 1] ---> String  from  indexes  -5  to  -1  in  steps  of  1  i.e. Sarma
print(a[::-1]) # a[0 : 18 : -1] ---> String  from  indexes  0  to 19 in  steps  of  -1  i.e. amras layaD raknaS
print(a[-1:-5:-1]) #  ---> String  from  indexes  -1  to  -6  in  steps  of  1  i.e. amra
print(a[ : : -2]) #  a[-1 : -19 : -2]  --->  String  from  indexes  -1  to   -18  in  steps  of  -2   i.e. arSlyDrka 
print(a[3 : -3]) # a[3 : -3 : 1] ---> String  from  indexes  3  to   -4  in  steps  of  1   i.e. kar Dayal 
print(a[2 : -5]) # a[0 : 18 : 1] ---> String  from  indexes  2 to   -6  in  steps  of  1   i.e. nkar Dayal
print(a[-1:-5]) # a[-1 : -5 : 1] ---> String  from  indexes  -1  to -4 in  steps  of  1  i.e. empty
print(a[3 : 3])  # empty 


#   0      1      2      3      4       5       6           7       8       9     10     11     12           13     14       15      16     17
#   S      a      n      k      a       r                    D       a       y      a       l                     S       a         r       m       a
#  -18   -17   -16   -15    -14   -13    -12        -11     -10    -9     -8    -7      -6          -5      -4       -3      -2      -1


#  Find  outputs  (Home  work)
a =  'A'
print(a[1]) #ERROR out of range 
print(a[1:]) #prints <space> becoz starts from 1 and no char so empty


# int()  function  demo  program
print(int(10.8))  #   10
print(int(True))  #  1
print(int(False)) # 0
print(int('25')) #25
print(int('0075')) #75
print(int(0B11010)) #26
print(0B11010) #26
print(int(0O6247)) # 3239
print(0O6247) # 3239
print(int(0XA7B9)) # 42937
print(0XA7B9) # 42937
print(int(3 + 4j)) # ERROR
print(int('25.4')) #ERROR first float conversion then int is possible
print(int('Ten')) #ERROR string can't convert to integer


'''
int()  function
----------------
1) What  does  int(x)  do  ?  --->  Converts  object  'x'  to  integer
'''
      

# float()  function  demo  program
print(float(25))  #  25.0
print(float(True)) # 1.0
print(float(False)) # 0.0
print(float('92')) # 92.0
print(float('36.4')) # 36.4
print(float('0075'))  #  75.0
print(float(0B1010101)) # 85.0
print(float(0O6247)) # 3239.0
print(float(0XA7B9)) # 42937.0
print(float(3 + 4j)) #ERROR 
print(float('Ten')) # ERROR string can't convert to float



'''
float()   function
--------------------
1) What  does  float(x)  do  ?  ---> Converts  object  'x'  to  float

'''
      

# complex()  function  demo  program
print(complex(3 , 4)) # 3+4j
print(complex(0 , 4)) #4j
print(complex(3)) # 3+0j
print(complex(3.8 , 4.6)) # 3.8+4.6j
print(complex(3.8)) # 3.8+0j
print(complex(3 , 4.5)) # 3+4.5j
print(complex(True , False)) # 1+0j
print(complex(True)) # 1+0j
print(complex(False)) # ERROR due to 0
print(complex(True , 4)) # 1+4j
print(complex('3')) # 3+0j
print(complex('3.8')) # 3.8+0j
print(complex(3 , '4'))  # ERROR becoz imag could not be in quotes
print(complex('3' , 4))  #ERROR due to 2nd argument is string 
print(complex('3' , '4')) # ERROR
print(complex('Ten')) #ERROR due to sring Ten


#  bool()  function  demo  program
print(bool(0)) # False
print(bool(10)) # True 
print(bool(-25)) # True
print(bool(0.0)) # False
print(bool(0.1))  #  True
print(bool(0 + 0j)) # False 
print(bool(10 + 20j)) # True 
print(bool(-15j)) # True
print(bool('False'))  #  True
print(bool('')) # False
print(bool('Hyd')) # True
print(bool(' ')) # True
print(bool('True')) # True



'''
bool()  function
------------------
1) What  does  bool(x)  do  ?  ---> Converts  object  'x'  to  True / False

2) Is  0  True  (or)  False ? ---> False
    What  about  non-zero ?  ---> True

3) Is  ''(i.e.  Empty  string)  True  (or) False ?  ---> False
    What  about  non-empty  string ?  --->	 True

4) When  is  x + yj  treated  as  False ?  ---> When  both  'x'  and  'y'  are  zeroes
     When  is  x + yj  treated  as  True ?  --->  When  either  'x'  is   non-zero  (or)  'y'  is  non-zero
'''


      # str()  function  demo  program
print(str(25))    #  '25'
print(str(10.8)) # '10.8'
print(str(3 + 4j)) # ERROR complex can't convert to string 
print(str(True)) # 'True'
print(str(False)) # 'False'
print(str(None)) # 'None'


'''
str()  function
-----------------
What  does  str(x)  do ?  ---> Converts  object  'x'  to  string
'''


# oct()  function  demo  program
print(oct(195))  # 0O303
print(oct(0B10101110010))  # 0O2562 
print(oct(0xA7B9)) # 0O123671 


'''
oct()  function
-----------------
1) What  does  oct(x)  do ?  --->  Converts  object  'x'  to  octal  number  where
								                    'x'  can  be  binary / decimal / hexa-decimal  number
'''


# hex()  function  demo  program
print(hex(25))  # 0X19
print(hex(0B10101111010111)) # 0XAF57
print(hex(0O6247)) # 0XCA7







'''
hex()  function
------------------
1) What  does  hex(x)  do ?  --->  Converts  object  'x'  to  hexa-decimal  number  where
								                     'x'  can  be  binary / decimal / octal  number
'''


# Find  outputs    (Home  work)
a = range(10 , 50 , 5)
print(type(a)) # <class 'range'>
print(a) # range(10, 50, 5)
print(*a) # 10 15 20 25 30 35 40 45
print(id(a)) # locating of range 
print(len(a)) # 8 
print(*a[2 : 7] , sep = ' , ') # 20, 25, 30, 35, 40
print(*a[ : : -1]) # 45 40 35 30 25 20 15 10
a[4] = 32 # ERROR becoz it is immutable
print(a * 2) # ERROR range can't be repeated


#  Find  outputs  (Home  work)
a = range(10 , 20) 
print(*a , sep = ',') #  10, 11, 12, 13, 14, 15, 16, 17, 18, 19
b = range(5) 
print(*b) # 0 1 2 3 4 
c = range(10 , 1 , -1)
print(*c , sep = '...') # 10...9...8...7...6...5...4...3...2
d = range(-10 , 0)
print(*d) # -10 -9 -8 -7 -6 -5 -4 -3 -2 -1
e = range(-10)
print(*e) # 0 -1 -2 -3 -4 -5 -6 -7 -8 -9
f = range(2 , 2)
print(*f) #empty
g = range(10 , 11 , 0.1) # No Float allowed in range class
h = range('A' , 'F') # No strings are allowed


#  Find  outputs  (Home  work)
r = range(10 ,  17 , 3)
a , b , c = r 
print(a , b , c) #10 13 16
r = range(3)   
x , y = r  #ERROR
p , q  , r , s = r  #ERROR
a , b , c = *r  #ERROR
m = r  
print(id(r)) # location of r 
print(id(m)) # same location of r 
