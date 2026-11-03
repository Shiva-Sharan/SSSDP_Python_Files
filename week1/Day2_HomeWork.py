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
print(0o9248) #prints 

# Find  outputs  (Home  work)
a = 0XA7B9
print(a) #prints 42973
print(type(a)) #prints <class 'int'>
b = 0xBEEF
print(b) #prints 48,879
print(A7B9) #ERROR becoz not assigned any 
print('A7B9') #prints A7B9
print(0XBEER) #ERROR due to R is present 
print(0XHYD) #ERROR due to Y is present
print(0xA7G9B) #ERROR due to G is present 

# Find outputs (Home  work)
a = 9248
print(a)
print(type(a))

#  Find  outputs  (Home  work)
a = "Rama Rao"
print(a)
print(type(a))
print(id(a))
b = 'Hyd'
print(b)
c = '''Hyd is green city.
Hyd is hitec city.
Hyd is beautiful city.'''
print(c)

# Index   demo  program  (Home  work)
a = 'Hyd'
print(How  to  print  'H'  of  object  'a')
print(How  to  print  'y'  of  object  'a')
print(How  to  print  'd'  of  object  'a')
print(a[3])
print(How  to  print  'd'  of  object  'a')
print(How  to  print  'y'  of  object  'a')
print(How  to  print  'H'  of  object  'a')
print(a[-4])
print(a[0] ==  a[-3])
a[2] = 'c'
print(25[0])
print('25'[0])
print(True[1])
print('True'[1])


#  Find  outputs  (Home work)
a = 'Hyd'
print(a * 3)
print(a * 2)
print(a * 1)
print(a * 0)
print(a * -1)
print(25 * 3)
print('25' * 3)
print('25' * 4.0)
print(3 * 'Hyd')
print('25' * True)


'''
Tricky  program

Find  outputs  (Home work)
'''
a = 'Hyd'
print(a , id(a))
a = a * 3  #  Is  it  valid
print(a , id(a))


# len()  function  (Home  work)
print(len('Hyd'))
print(len('Rama Rao'))
print(len('9247'))
print(len(''))
print(len(' '))
print(len(689))


# Find  outputs  (Home  work)
a = """"Hyd"""
print(a)
print(len(a))
print(a[0])
print("""Hyd"""")
b = """Hyd"""
print(b)
print(len(b))


# Find  outputs
a = 'Sankar Dayal Sarma'
print(a[7 : 12])
print(a[7 : ])
print(a[ : 6])
print(a[ : ])  #  a[0 : 18 : 1]  --->  String  from  indexes  0  to  17  in  steps  of  1  i.e. Sankar Dayal Sarma
print(a[:  : ])
print(a[1 : 10 : 2])
print(a[0 : : 2])
print(a[1 : : 2])
print(a[-5 : -1])
print(a[::-1])
print(a[-1:-5:-1])
print(a[ : : -2]) #  a[-1 : -19 : -2]  --->  String  from  indexes  -1  to   -18  in  steps  of  -2   i.e. arSlyDrka
print(a[3 : -3])
print(a[2 : -5])
print(a[-1:-5])
print(a[3 : 3])


#   0      1      2      3      4       5       6           7       8       9     10     11     12           13     14       15      16     17
#   S      a      n      k      a       r                    D       a       y      a       l                     S       a         r       m       a
#  -18   -17   -16   -15    -14   -13    -12        -11     -10    -9     -8    -7      -6          -5      -4       -3      -2      -1


#  Find  outputs  (Home  work)
a =  'A'
print(a[1])
print(a[1:])


# int()  function  demo  program
print(int(10.8))  #   10
print(int(True))  #  1
print(int(False))
print(int('25'))
print(int('0075'))
print(int(0B11010))
print(0B11010)
print(int(0O6247))
print(0O6247)
print(int(0XA7B9))
print(0XA7B9)
print(int(3 + 4j))
print(int('25.4'))
print(int('Ten'))


'''
int()  function
----------------
1) What  does  int(x)  do  ?  --->  Converts  object  'x'  to  integer
'''
      

# float()  function  demo  program
print(float(25))  #  25.0
print(float(True))
print(float(False))
print(float('92'))
print(float('36.4'))
print(float('0075'))  #  75.0
print(float(0B1010101))
print(float(0O6247))
print(float(0XA7B9))
print(float(3 + 4j))
print(float('Ten'))



'''
float()   function
--------------------
1) What  does  float(x)  do  ?  ---> Converts  object  'x'  to  float

'''
      

# complex()  function  demo  program
print(complex(3 , 4))
print(complex(0 , 4))
print(complex(3))
print(complex(3.8 , 4.6))
print(complex(3.8))
print(complex(3 , 4.5))
print(complex(True , False))
print(complex(True))
print(complex(False))
print(complex(True , 4))
print(complex('3'))
print(complex('3.8'))
print(complex(3 , '4'))  
print(complex('3' , 4))  
print(complex('3' , '4')) 
print(complex('Ten'))


#  bool()  function  demo  program
print(bool(0)) 
print(bool(10)) 
print(bool(-25)) 
print(bool(0.0))
print(bool(0.1))  #  True
print(bool(0 + 0j))
print(bool(10 + 20j))
print(bool(-15j))
print(bool('False'))  #  True
print(bool(''))
print(bool('Hyd'))
print(bool(' '))
print(bool('True'))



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
print(str(10.8))
print(str(3 + 4j))
print(str(True))
print(str(False))
print(str(None))


'''
str()  function
-----------------
What  does  str(x)  do ?  ---> Converts  object  'x'  to  string
'''


# oct()  function  demo  program
print(oct(195))  
print(oct(0B10101110010))  
print(oct(0xA7B9)) 


'''
oct()  function
-----------------
1) What  does  oct(x)  do ?  --->  Converts  object  'x'  to  octal  number  where
								                    'x'  can  be  binary / decimal / hexa-decimal  number
'''


# hex()  function  demo  program
print(hex(25))  
print(hex(0B10101111010111)) 
print(hex(0O6247)) 







'''
hex()  function
------------------
1) What  does  hex(x)  do ?  --->  Converts  object  'x'  to  hexa-decimal  number  where
								                     'x'  can  be  binary / decimal / octal  number
'''


# Find  outputs    (Home  work)
a = range(10 , 50 , 5)
print(type(a))
print(a)
print(*a)
print(id(a))
print(len(a))
print(*a[2 : 7] , sep = ' , ')
print(*a[ : : -1])
a[4] = 32
print(a * 2)


#  Find  outputs  (Home  work)
a = range(10 , 20)
print(*a , sep = ',')
b = range(5)
print(*b)
c = range(10 , 1 , -1)
print(*c , sep = '...')
d = range(-10 , 0)
print(*d)
e = range(-10)
print(*e)
f = range(2 , 2)
print(*f)
g = range(10 , 11 , 0.1)
h = range('A' , 'F')


#  Find  outputs  (Home  work)
r = range(10 ,  17 , 3)
a , b , c = r  
print(a , b , c) 
r = range(3)   
x , y = r   
p , q  , r , s = r 
a , b , c = *r  
m = r  
print(id(r)) 
print(id(m))
