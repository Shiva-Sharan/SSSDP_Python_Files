n = input('Enter any expression terminated by  = : ')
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