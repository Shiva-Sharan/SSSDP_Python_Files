'''
(Home  work)
Write  a  program  to  determine  frequency  of  each  vowel  in  the  string  in  alphabetical  order (Ignoring  the  case)

Let  input  be  RamA    raO
What  is  the  output ?  --->  {'A' : 3 , 'O' : 1}
'''
def  freq_vowel(str):
	'''
	How  to  return  dictionary  with  each  vowel  and  its  frequency
	'''
	high = str.upper()
	s = set(high)
	d = {x : high.count(x) for x in s if x in 'AEIOU'}
	return d

			 
# End  of  the function	
a = input('Enter the string : ') # How  to  read  string
b = freq_vowel(a) # How  to  call  freq_vowel()  function
print(b) # How  to  print  the  result

'''
(Home  work)
Write  a  program  to  determine  frequency  of  each  vowel  in  the  string  in  alphabetical  order (Ignoring  the  case)

Let  input  be  RamA    raO
What  is  the  output ?  --->  {'A' : 3 , 'O' : 1}
'''
def  freq_vowel(str):
	'''
	How  to  return  dictionary  with  each  vowel  and  its  frequency
	'''
	return {x : str.upper().count(x) for x in set(str.upper()) if x in 'AEIOU'}
			 
# End  of  the function	
a = input('Enter the string : ') # How  to  read  string
b = freq_vowel(a) # How  to  call  freq_vowel()  function
print(b) # How  to  print  the  result