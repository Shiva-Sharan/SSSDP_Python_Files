# 1)
def letter(string):
    result = ''
    for i in string:
        result += i
        print(result)

n = input('Enter the string : ')
letter(n)

# 2)
def words(string):
    rev = string.split()
    result = ''
    for i in rev:
        result += i
        
n = input('Enter the string : ')
b = words(n)
print(b)

# 3) 
def count(string):
    temp = string.lower()
    temp1 = set(temp)
    cnt = 0
    for i in temp1:
        if (i.upper() in string) and (i in string ):
            cnt += 1
    return cnt    

n = input('Enter the string : ')
b = count(n)
print(b)

# 4)
def longest_word(string): 
    temp = string.split()
    result = ''
    for i in temp:
        if len(i) > len(result):
            result = i
    return result 

n = input('Enter the string : ')
b = longest_word(n)
print(b)