'''
Let  input  be  ['Swathi' , 'King' , 'Anand' , 'Srinivas' , 'Zebra' , 'Amar' ]

Output : [['Swathi' , 'Srinivas'] , ['Anand' , 'Amar'] , ['Zebra'] , ['King']]

1) Do  not  sort  the  lists

2) What  is  list  b ?  --->   First  char  of  each  string  in  input  list  without  duplicates

3) What  does  list  'b'  finally  have ?  --->  ['S' , 'K' , 'A' , 'Z']
    
4) c = []

5) Iteartion  1 :  d  = ['Swathi' , 'Srinivas']
                           c =  [['Swathi' , 'Srinivas']]

6) Iteartion  2 :  d  =  ['King']
                           c =  [['Swathi' , 'Srinivas'] , ['King']]

7) Iteartion  3 :  d  =  ['Anand' , 'Amar']
                           c =   [['Swathi' , 'Srinivas'] , ['King'] , ['Anand' , 'Amar']]

8) Iteartion  4 :  d  =  ['Zebra']
                           c =   [['Swathi' , 'Srinivas'] , ['King'] , ['Anand' , 'Amar'] , ['Zebra']]
'''
def   nested_list(a):
	'''
	How  to  obtain  list  of  first  char  in  each  string  of  list  'a'  without  duplicates
	How  to  create  an  empty  list  'c'
	How  to  store  results  in  list  'c'
	How  to  return  list  'c'
	'''
	b = []
	for x in a:
		if x[0] not in b:
			b.append(x[0])
	c = [[j for j in a if j.startswith(i)] for i in b]
	c.sort(key=lambda x:len(x), reverse=True)
	return c
# End  of  the  function	
a = ['Swathi' , 'King' , 'Anand' , 'Srinivas' , 'Zebra' , 'Amar' ]
#a = eval(input('Enter  list  of  strings :  '))	
print('Result : ' , nested_list(a))