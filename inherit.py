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
