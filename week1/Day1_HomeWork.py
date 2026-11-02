# float  object  demo  program (Home  work)
a = 10.8
print(a)  #prints 10.8 
print(type(a)) #prints class of a like <class 'float'>
print(id(a)) #prints location of a like 10000
a = 25. #ERROR due to after decimal no numbers
print(a) 
print(type(a)) 
a = .689 
print(a) #prints 0.689
a = 3.4E2
print(a) #prints 3.4 * 10 ^ 2 
print(type(a)) #prints <class 'float'>
a = 9.62e-2
print(a) #prints 9.62 * 10 ^ -2 
print(9.8.2) #ERROR


# complex object demo program
a = 3 + 4j
print(a) #print 3+4j 
print(type(a)) #prints <class 'complex'>
print(id(a)) #prints location like 2000
print(a . real) #prints 3.0
print(a . imag) #print 4.0
print(type(a . real)) #prints <class 'float'>
print(type(a . imag)) #prints <class 'float'>


# Find outputs (Home work)
a = 6j
print(a) #prints 0+6j to terminal
print(type(a)) #prints <class 'complex'>
print(a . real) #prints 0.0
print(a . imag) #prints 6.0
print(5 + j6)  #prints 5+6j
print(3 + 4i) #prints 3+4i
print(4 + j) #ERROR
print(4 + 1j) #prints 4+1j
print(4 + 0j) #ERROR


# bool object demo program  (Home  work)
a = True
print(a) #prints True
print(type(a)) #prints <class 'bool'>
print(id(a)) #prints address like 30000
a = False
print(a) #prints False
print(type(a)) #prints <class 'bool'>
print(True + True) #prints 2
print(True + False) #prints 1
print(False + True) #prints 1
print(False + False) #prints 0
print(True + True + True) #prints 3
print(25 + 10.8 + True) #prints 31.8
print(True > False)  #prints True
print(True) #prints True
print(False) #prints True 
print(true) #ERROR
print(false) #ERROR
