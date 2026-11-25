# Find  outputs  (Home  work)
def    f1(a , b , c):
          print(F'a  :  {a}    \t  b  :  {b}  \t  c :  {c}')
# End  of  the  function
f1(a = 10 , b = 20 , c = 30) # a : 10   b : 20  c : 30
f1(25 , 10.8 , 'Hyd') # a : 25  b : 10.8    c : Hyd
f1(b = 40.7 , a = 50.2 , c = 60.5) # a : 50.2   b : 40.7    c : 60.5
f1(c = 'Hyd' , b = 'Sec' , a = 'Cyb') # a : Cyb b : Sec c : Hyd
f1(c = 3 + 4j , a = True , b = None) # a : True b : None    c : 3+4j
f1(25 , c = 10.8 , b = 'Hyd') # a : 25  b : Hyd c : 10.8
f1(a = 100 , 200 , 300) # ERROR cause after KA, PA is not allowed
f1(True , None , b = 'Hyd') # ERROR becoz 
f1(10 , 20 , x = 30) # ERROR becoz there is no x
f1(10 , 20)  # ERROR need 3 args but got 2 

# Find  outputs (Home  work)
def    disp(empno , ename , sal):
        print(F'Emp  Number : {empno:4}  \t  Emp  Name : {ename:15}  \t  Salary : {sal}')
# End  of  the  function
disp(25 , 'Rama Rao' , 10000.0) # Emp  Number : 25  <tab>  Emp  Name : Rama Rao  <tab>  Salary : 10000.0
disp(ename = 'Sita' , sal = 20000.0 , empno = 35) # Emp  Number : 25  <tab>  Emp  Name : Sita  <tab>  Salary : 20000.0
x = 'Rama  Rao'
y = 30000.0
z = 20
disp(x , y , z) # Emp  Number : Rama Rao  <tab>  Emp  Name : 30000.0  <tab> Salary : 20

#  Tricky  program
# Find  outputs (Home  work)
def    f1(a , b , c):
	return  a + b * c
#end  of  the  function
print(f1(3 , 4 , 5)) # 23
print(f1(*[6 , 7 , 8])) # 62
print(f1([6 , 7 , 8])) # ERROR only list is provided as one arg
print(f1(*{1 : 2 , 3 : 4 , 5 : 6})) # 16
print(f1(**{'c' : 2 , 'b' :  4 , 'a' : 6})) # 14
print(f1({'c' : 2 , 'b' :  4 , 'a' : 6})) # ERROR dictionar as one arg
print({**{'c' : 2 , 'b' :  4 , 'a' : 6}}) # {'c' : 2 , 'b' :  4 , 'a' : 6}
print(f1(**{'c' : 2 , 'a' : 4 , 'x' : 6})) # x is not a arg in f1
print(**{'c' : 2 , 'b' :  4 , 'a' : 6}) # ERROR cause needed {}

# Identify  Error (Home  work)
a = [10 , 20 , 15 , 5 , 12]
print(25 , 10.8 , 'Hyd' , separator = '\t') # ERROR print() doesn't have seperator argument
print(25 , 10.8 , 'Hyd' , endofline = '\t') # ERROR print() doesn't have endofline argument
print(25 ,  sep = '\t' , 10.8 , end = '\t' , 'Hyd') # PA,KA allowed but not KA,PA

# Keyword  only   arguments  demo  program
def   f1(* , a , b):
        print(F'a  :  {a}  \t  b :  {b}')
# End  of  the  function
f1(a = 10 , b = 20) # a : 10 <tab> b : 20
f1(b = 30 , a = 40) # a : 40 <tab> b : 30
f1(50 , 60) # ERROR need KA only
f1(70 , b = 80) # ERROR after * there are args in header so only KA allowed
f1(a = 15 , 25) # ERROR after * there are args in header so only KA allowed

#Find  outputs (Home  work)
def  f1(a , * , b , c):
        print(F'a  :  {a}  \t  b :  {b}  \t  c  :  {c} ')
# End  of  function
f1(10 , b = 20 , c = 30) # a : 10 <tab> b : 20 <tab> c : 30
f1(a = 40 , b = 50 , c = 60) # a : 40 <tab> b : 50 <tab> c : 60
f1(c = 100 , b = 90 , a = 80) # a : 80 <tab> b : 90 <tab> c : 100
f1(70 , 80 , c = 90) # ERROR b should be KA only
f1(70 , 80 , 90) # ERROR b and c must and should be KA 
f1(c = 15 , b = 25 , 35) # ERROR after KA, PA is not permitted

# Identify error (Home  work)
def   f1(a  , b , *): # ERROR after * need atleast one arg
        pass

# Positional  only  arguments  demo  program
def   f1(a , b , /):
        print(F'a  :  {a}  \t  b  :  {b}')
# End  of   the  function
f1(10 , 20) # a : 10 <tab> b : 20
f1(a = 30 ,  b = 40) # a, b are before / so they should  be only PA
f1(50 , b = 60) # a, b are before / so they should  be only PA
f1(a = 70 , 80) # a, b are before / so they should  be only PA

# Find  outputs (Home  work)
def  f1(a , b , / , c):
        print(F'a  :  {a}  \t  b :  {b}  \t  c  :  {c} ')
# End  of  function
f1(10 , 20 , 30) # a : 10 <tab> b : 20 <tab> c : 30
f1(40 , 50 , c = 60) # a : 40 <tab> b : 50 <tab> c : 60
f1(a = 70 , b = 80 , c = 90) # a, b are before / so they should  be only PA
f1(a = 100 , b = 110 , 120) # a, b are before / so they should  be only PA
f1(a = 130 , 140 , c = 150) #  a, b are before / so they should  be only PA
f1(160 , b = 170 , 180) # a, b are before / so they should  be only PA
f1(190 , b = 200 , c = 210) # a, b are before / so they should  be only PA

# Find outputs(Home  work)
def  f1(a , b , / , c , d , * , e  , f):
        print(F'a  :  {a}  \t  b  :  {b}  \t  c  :  {c}  \t  d  :  {d}  \t  e  :  {e}  \t  f  :  {f}')
# End of the function 
f1(10 , 20 , 30 , d = 40 , e = 50 , f = 60) # a : 10 <tab> b : 20 <tab> c : 30 <tab> d : 40 <tab> e : 50 <tab> f : 60
f1(1 , b = 2 , c = 3 , d = 4 , e = 5 , f = 6) # a, b are before / so they should  be only PA
f1(1 , 2 , 3 , 4 , 5 , f = 6) # e are after * so they should  be only KA
f1(10 , 20 , c = 30 , 40 , e = 50 , f = 60) # ERROR no PA is allowed after KA
f1(10 , 20 , 30 , 40 , e = 50 , f = 60) # # a : 10 <tab> b : 20 <tab> c : 30 <tab> d : 40 <tab> e : 50 <tab> f : 60

# Identify error (Home  work)
def  f1(/ , a , b ,  c): # ERROR before / atleast one arg is required
        pass
def   f2(a , b , c , *): # ERROR after * atleast one arg is required
        pass

# Identify  error  (Home  work)
def  f4(* , a , b , c , /): # ERROR cause after * only KA also before / only PA that rasie conflicts
	        pass

# Find  outputs  (Home  work)
def  f1(x):
	print('1st  function : ' , x)
def  f1(y):
	print('2nd  function : ' , y)
def  f1(z):
	print('3rd  function : ' , z)
f1(z = 10) # 3rd function :  10
f1(y = 20) # ERROR no y is in f1 function
f1(x = 30) # ERROR no x is in f1 function

# Default  arguments  demo  program
def   add(a  , b = 20 , c = 30):
        return   a + b + c
#end  of  the  functiom
print(add(100)) # 150
print(add(100 , 200)) # 330
print(add(100 , 200 , 300)) # 600
print(add(100 , c = 200)) # 320
print(add(c = 100 , b = 200 , a = 300)) # 600
print(add(c = 100 , a = 200)) # 320
print(add()) # ERROR becoz a is needed
print(add(a = 100 , 200)) # ERROR after KA, PA is not allowed
print(add(100 ,  , 300)) # ERROR empty arg is not allowed
print(add(100 ,  b , 300)) # there is no global b

# Identify  Error
def   f1(a = 10 ,  b ,  c = 20 ,  d): # ERROR because after default args, non-default are not permitted
	pass
def   f2(b , d , a = 10 , c = 20): 
	pass

#  Find  outputs (Home  work)
def   f1(a = 10):
        print(a)
# End  of  the  function
f1(20) # 20
f1() # 10
f1(a = 30) # 30

# Find  outputs (Home  work)
def  add(a , b , c = 10 , d = 20):
        return  a + b + c + d
# End  of  the  function
print(add(100 , 200)) # 330
print(add(100 , 200 , 300)) # 620
print(add(100 , 200 , 300 , 400)) # 1000
print(add(b = 100 , a = 200)) # 330
print(add(100 , 200 , d = 300)) # 610
print(add(d = 100 , a = 200 , b = 300)) # 610
print(add(c = 100 , d = 200 , 300 , 400)) # after KA, PA's are not allowed
print(add(100 , 200 , c = 300 , x = 400)) # ERROR there is no x in func
print(add()) # ERROR need atleast 2 args

#  Find  outputs (Home  work)
def    f1(x = 25):
        return  x
def   f2(x):
        return  x
# End  of  the  function
print(f1(10)) # 10
print(f1()) # 25
print(f2(20)) # 20
print(f2()) # ERROR need arg 

# Find  outputs (Home  work)
def   disp(ch = '*' , n = 4):
        print(ch *  n)
# End of the function
disp('-' , 6) # ------
disp('$') # $$$$
disp() # ****
disp(n = 5) # *****
disp(5) # 20
disp(n = 7 , ch = '%') # %%%%%%%
disp(7 , '@') # ERROR int and string can't multiply
disp(7 , n = 6) # 42
disp(ch = '!' ,  5) # PA is not allowed after KA

# Find  outputs (Home  work)
def  power(a , b  =  2):
        return  a ** b
# End  of the function
print(power(2 , 6)) # 2 ^ 6
print(power(5)) # 5 ^ 2
print(power(b = 3 , a = 4.5)) # 4.5 ^ 3
print(power(3 + 4j)) # 3+4j ^ 2
print(power(True)) # 1 ^ 2
def   power(b = 2 , a): # ERROR because after default args, non-default are not permitted
 	 pass

# Find outputs  (Home  work)
def   add(a , b):
	print('2-argument  function')
	return a + b
def  add(a , b , c):
	print('3-argument  function')
	return a + b + c
def  add(a  = 1 , b  = 2 , c   = 3 , d = 4):
	print('4-argument  function')
	return a + b  + c + d
# End  of  the  function
print(add(10 , 20 , 30 , 40)) # 4-argument <next-line> 1000
print(add(50 , 60 , 70)) # 4-argument <next-line> 184
print(add(80 , 90)) # 4-argument <next-line> 177
print(add(100)) # 109
print(add()) # 10

# Find outputs  (Home  work)
def  disp(a , b):
        print('2-argument function  :  ' , a , b)
def  disp(a , b , c , d):
        print('4-argument  function  :  ' , a , b , c , d)
def disp(a , b , c = 25):
        print('3-argument  function  :  ' , a , b , c)
# End  of  the  function
disp(10 , 20 , 30) # 3-argument  function  :  10 20 30
disp(40 , 50 , 60 , 70) #ERROR needed only 3 but got 4
disp(80 , 90) # 195

# Find  outputs(Home  work)
def  add(* , a = 10 , b = 20):
        return  a + b
# End  of  the  function
print(add(a = 30 , b = 40)) # 70
print(add()) # 30
print(add(a = 50)) # 70
print(add(b = 60 , a = 70)) # 130
print(add(80 , 90)) # ERROR only KA is allowed

# Find  outputs(Home  work)
def  add(a = 10 , b , c): # ERROR because after default args, non-default are not permitted
        pass
def  add( * , a = 10 , b , c ):
        return  a + b + c
# End  of  the  function
print(add(a = 30 , b = 40 , c = 50)) # 120
print(add(b = 60 , c = 70)) # 140
print(add(c = 80 , b = 90 , a = 100)) # 270
print(add(c = 25 , a = 43)) # 78
print(add(1 , 2 , 3)) # ERROR input must and should be KA 
def  add(a , b = 10 ,  c ,  * , d  , e = 20 , f): # ERROR because after default args, non-default are not permitted
		pass

# Find  outputs
def  f1(a , b , c = 25 , d = 'Hyd' , e = [10 , 20 , 30] , f = (40 , 50 , 60)):
        pass
def   f2(x , y , z):
	pass
def   f3(x , y , z = 10.8):
	pass
#End of the function
print(f1 . __defaults__) # (25, [10,20,30], (40,50,60))
print(type(f1 . __defaults__)) # <class 'tuple'>
print(f2 . __defaults__) # None
print(type(f2 . __defaults__)) # <class 'NoneType'>
print(f3 . __defaults__) # (10.8,)

# Find  output (Home  work)
def   f1(a = []):
        pass
print(f1 . __defaults__) # ([],)