def mov_zero(a):
    ctr = 0
    while 0 in a:
        a.remove(0) 
        ctr += 1

    a.extend([0]*ctr)
    return a

if __name__ == '__main__':
    try:
        lst = eval(input('Enter List : '))
        a = mov_zero(lst)
        print(a)
    except ValueError:
        print('Elements must be in a list')
    except NameError:
        print('Input cannot be a string')