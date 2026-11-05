#  Find  outputs  (Home  Work)
a = [25 , 10.8 , 'Hyd' , True , 3 + 4j , None , 'Hyd' , 25]
print(a)
print(*a)
print(type(a))
print(id(a))
print(len(a))
a[2] = 'Sec'
print(a)
print(a[2 : 5])


#  Find  outputs  (Home  Work)
a = [25 , 10.8 , 'Hyd' , True , 3 + 4j , None , 'Hyd' , 25]
print(a)
print(*a)
print(type(a))
print(id(a))
print(len(a))
a[2] = 'Sec'
print(a)
print(a[2 : 5])


#  Find  outputs  (Home  work)
a = [25 , 10.8 , 'Hyd']
print(a)
print(id(a))
print(a * 3)
print(a * 2)
print(a * 1)
print(a * 0)
print(a * -1)
print(a * 4.0)
a = a * 3
print(a)
print(id(a))
a = [25]
print(a , id(a))
print(a * a)


# list()  function  demo  program
a = list('Hyd')
print(a)
print(type(a))
print(len(a))
b = (10 , 20 , 15 , 18)
print(list(b))
print(list(range(5)))
print(list(25))


'''
list()  function
-----------------
1) What  does  list(sequence)  do ?  ---> Converts  sequence  to  list

2) Is  list(non-sequence)  valid ?  ---> No  becoz  list()  function  expects  sequence  only

3) What  does  list(No-args)  do ?  ---> Returns  an  empty  list  i.e.  []

4) Finally  list()  function  does  typecasting
'''


# Find  outputs
a = [ ]
print(type(a))
print(a)
print(len(a))
b = list()
print(b)
print(len(b))


# Slice  demo  program (Home  work)
#        0      1          2         3         4        5        6        7
list = [25 , 10.8 , 3 + 4j , 'Hyd' , True , None , 10.8 , 'Hyd']
#       -8     -7       -6        -5         -4      -3       -2        -1
print(list[2 : 7])
print(list[ : : ])
print(list[:])  #  list[0 : 8 : 1]  --->  List  from  indexes  0  to  7  in  steps  of  1  i.e.  [25 , 10.8 , 3 + 4j , 'Hyd' , True , None , 10.8 , 'Hyd']
print(list[ : : -1])
print(list[ : : 2])
print(list[1 : : 2])
print(list[ : : -2]) #  list[-1 : -9 : -2]  --->  List  from  indexes  -1   to  -8   in  steps  of  -2  i.e. ['Hyd' , None , 'Hyd' , 10.8]
print(list[-2 : : -2])
print(list[1 : 4])
print(list[-4 : -1])
print(list[3 : -3])
print(list[2 : -5])
print(list[-1:-5])


#  Find  outputs  (Home  work)
a =  [25]
print(a[1])
print(a[1:])


#  Tricky  program
#  Find  outputs  (Home  work)
#     0     1     2    3     4
a = [10 , 20 , 30 , 40 , 50]
print(a , id(a))
a[1 : 4] = [60 , 70]
print(a , id(a))
a[2: 4] = [100 , 200 ,  300]
print(a , id(a))


# List  packing
a = 25
b = 10.8
c = 'Hyd'
d = True
e = [a , b , c , d] 
print(e) 
print(type(e))


# List  unpacking
list = [25 , 10.8 , 'Hyd' , True]
a , b , c , d = list
print('a : ' , a)  
print('b : ' , b) 
print('c : ' , c) 
print('d : ' , d) 
x , y , z = *list  
x , y , z = list  
a , b , c , d , e = list


#  Find  outputs  (Home  work)
#        0       1      2          3         4        5         6        7
list = [25 , 10.8 , 3+4j , 'Hyd' , True , None , 10.8 , 'Hyd']
x ,  y = list[3 : 5]
print('x : ' , x)
print('y : ' , y)
for  x  in  list[2 : 7]:
	print(x)


#  Find  outputs  (Home  work)
a = (25 , 10.8 , 'Hyd' , True , 3+4j , None , 'Hyd' , 25)
print(a)
print(*a)
print(type(a))
print(len(a))
print(a[2 : 5])
print(*a[2 : 5])
a[2] = 'Sec'
a . append('Sec')
a . remove('Hyd')
a =  10 , 20 , 30
print(a)
print(a * 2)
a = 40 , 50 , 60,
print(a)
print(type(a))


# Find  outputs  (Home  work)
a = (25)
b = 25,
c = 25
d = (25,)
print(type(a))
print(type(b))
print(type(c))
print(type(d))
print(a * 4)
print(b * 4)
print(c * 4)
print(d * 4)


# tuple()  function  demo  program  (Home  work)
a = tuple('Hyd')
print(a)
print(type(a))
print(len(a))
b = [10 , 20 , 15 , 18]
print(tuple(b))
print(tuple(range(5)))
print(tuple(25))


'''
tuple()  function
-------------------
1) What  does  tuple(sequence)  do ?  --->  Converts  sequence  to  tuple

2) Is  tuple(non-sequence)  valid ?  --->  No  becoz  tuple()  function  expects  sequence

3) What  does  tuple(No-args)  do ?  --->  Returns  an  empty  tuple
'''


# Find  outputs (Home  work)
a = ()
print(type(a))
print(a)
print(len(a))
b = tuple()
print(b)
print(len(b))


# Tricky program
# Find  outputs (Home  work)
a = (10 , 20 , 30)
print(a)
print(id(a))
a = a * 2  #  Valid / Invalid
print(a)
print(id(a))


# Find  outputs   (Home  work)
a = 25
b = 10.8
c = 'Hyd'
d = True
x = a , b , c , d
print(x)
print(type(x))


# Find  outputs   (Home  work)
tpl = 25 , 10.8 , 'Hyd' , True
a , b , c , d = tpl
print(a)
print(b)
print(c)
print(d)
p , q , r , s = *tpl
x , y , z = tpl
m , n , o , p , r = tpl


#  set  object  demo  program  (Home  work)
a = {25 , 10.8 , 'Hyd' , True , 3+4j , None , 25 , 'Hyd'}
print(a)
print(type(a))
print(len(a))
print(a[2])
print(a[1 : 4])
a[2] = 'Sec'
print(a * 2)
print(a * a)


# Tricky  program
# Find  outputs (Home  work)
a = {1 , 'Hyd' , False , True , 0.0 , '' , 1.0 ,  0}
print(a)
print(len(a))
print(type(a))


#  set()  function demo  program
a = set('Rama rAo')
print(a)
print(len(a))
print(set([10 , 20 , 15 , 20]))
print(set((25 , 10.8 , 'Hyd' , 10.8)))
print(set(range(10 , 20 , 3)))
print(set(25))
print(set([25 , 10.8 , [] , 'Hyd']))


'''
set()  function
-----------------
1) What  does  set(sequence)  do ?  --->  Converts  sequence  to  set

2) Is  set(non-sequence)  valid ?  ---> No  becoz  set()  function  expects  sequence

3) What  does  set(No-args)  do ?  --->  Returns  an  empty  set
'''


# Find  outputs  (Home  work)
a =   [ ]
b =   ( )
c =   {}
d =   set()
print(type(a))
print(type(b))
print(type(c))
print(type(d))
print(a)
print(b)
print(c)
print(d)


# Tricky  program
# add()  and  remove()  methods  (Home  work)
a = set()
a . add(25)
a . add(10.8)
a . add('Hyd')
a . add(True)
a . add(None)
a . add('Hyd')
a . add(1)
print(a)
print(len(a))
a . remove(25)
print(a)
a . append(100)
a . add(set())
a . add(())
a . add([])
print(a)
a . add({})


# How  to  print  set  in  two  differnet ways  (Home  work)
a = {25 , True , 'Hyd' , 10.8}
print('set  with  print  function')
print(???)
print('Iterate  thru  set  with  for  loop')
How  to  iterate  thru  set  with  for  loop


#  Find  outputs
print((32 , 40.6 , [39 , 54.8] , 'Hyd')) 
print({(32 , 40.6 , [39 , 54.8] , 'Hyd')})


# Find  outputs  (Home  work)
a = 'Hyd'
b = True
c = 25
d = 1
e = 'Hyd'
s = {a , b , c , d , e}
print(s)
print(len(s))
print(type(s))


# Find  outputs  (Home  work)
s = {'Hyd',  25,  True,  10.8 }
print(s)
a , b , c , d = s
print(a)
print(b)
print(c)
print(d)


# Find  outputs  (Home  work)
a = {10 : 'Ramesh' , 20 : 'Kiran' , 15 : 'Amar' , 18 : 'Sita'}
print(a)
print(type(a))
print(How  to  print  value  key  10)
print(How  to  print  value  key  20)
print(How  to  print  value  key  15)
print(How  to  print  value  key  18)
print(a[19])
print(a[0])
print(a['Amar'])
How  to  moify  value  of   key  15  to  'Krishna'
How  to  remove  20 :  'Kiran'  from  dict  'a'
How  to  append  25 : 'Vamsi'  to  dict  'a'
print(a)
print(len(a))
print(a * 2)


# Find  outputs  (Home  work)
a = {10 : 'Hyd' , 10 : 'Sec'}
print(a)
print(len(a))
b = {'R' : 'Red' , 'G' : 'Green' , 'B' : 'Blue' , 'Y' : 'Yellow' , 'G' : 'Gray' , 'B' : 'Black'}
print(b)
print(len(b))


#  Tricky  program
# Find output  (Home  work)
a = {True : 'Yes' , 1 : 'No' , 1.0 : 'May  be'}
print(a)
print(len(a))


# Find  outputs
a = { [ ] : 25}
b = { ( ) : 25}
print(b)
c = { { } : 25}
d = {'Ramesh' : [9948250500, 9848565090, 9440250404]}
print(d)
print(len(d))
e = {set() : 10.8}


# Find  outputs
a = {}
print(type(a))
print(len(a))
print(a)
b = dict()
print(type(b))
print(len(b))
print(b)


# How  to  print  dictionary  in  different  ways
a  =  {10 : 'Ramesh' ,  20 : 'Kiran' , 15 : 'Amar' , 18 : 'Sita'}
print('Dictionary  with  print  function')
How  to  print  dictionary  with  print()  function
print('Keys  of  dictionary')
How  to  iterate  thru  each  key  of  dict  'a'  with  for  loop
print('Values  of  dictionary')
How  to  iterate  thru  each  value  of  dict  'a'  with  for  loop
print('Tuples  of  dict_items   object')
How  to  iterate  thru  each  tuple  of  dict  'a'  with  for  loop
print('Elements  of  each   tuple')
How  to  print  elements  of  each  tuple  in  the  list  of  dict_items  object
print('Keys  and  values  of  dictionary')
How  to  print  each  key  and  corresponding  value  in  dict  'a'
