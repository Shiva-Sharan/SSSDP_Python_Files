'''
Repeat  student  program  for  'n'  students

1) import  student  class  defined in  prog9a  but  do  not  rewrite

2) Use  list  of  objects
'''
# from  prog9a  import  student
# How  to  read  number  of  students  into   variable  'n'
# How  to  store  'n'  student  class  objects   in  list  'a'
# How  to   read  each  student  data  into   the  object  held  by  the  list
# How  to   store  results  in   each  object  held  by  the  list
# How  to   print  each  object  held  by  the  list
from Class import Student 
n = int(input('Enter the number of students marks to enter : '))
a = []
for i in range(n):
    s = Student()
    s.get()
    s.compute()
    a.append([s.roll, s.name, s.gender, s.total, s.avg, s.grade])

for x in a:
    for j in range(len(x)):
        print(x[j], end = '\t')
    print()
