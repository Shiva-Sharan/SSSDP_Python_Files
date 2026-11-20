'''n = input('Enter any expression terminated by  = : ')
op = ''
iter = 0
number = ''
ele = []
ops = ['']
while op != '=':
    try:
        if type(int(n[iter])) == int:
          number += n[iter]     
    except:
        ele.append(int(number))
        op = n[iter]
        ops.append(n[iter])
        number = ''
    iter += 1
iter1 = 0
sum = ele[iter1]
while ops[iter1] != '=':
    match ops[iter1]:
        case '+':
            sum += ele[iter1]
        case '-':
            sum -= ele[iter1]
        case '*':
            sum *= ele[iter1]
        case '/':
            sum /= ele[iter1]
    iter1 += 1
print(sum)
'''

lst = eval(input('Enter any  list : '))
a = eval(input('Enter the element to be searched : '))
str = ''
while str != 'n':
	for i in range(len(lst)):
		if lst[i] == a:
			print(f'Found at index : {i}')
			break
	else:
		print('Not Found')
	str = input('Would you like to search for another element (y/n)? : ')
	while str not in ('n', 'N', 'y', 'Y'):
		str = input('Would you like to search for another element (y/n)? : ')
	if str in ('y', 'Y'):
		a = eval(input('Enter the element to be searched : '))