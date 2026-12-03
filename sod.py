n = input('Enter any one character : ')
if n.isalnum():
    print('Alpha numeric character')
    if n.isalpha():
        print('Alphabet Character')
        if n.isupper():
            print('Upper case alphabet')
        else:
            print('Lower case alphabet')
    else :
        print('Digit character')
elif n.isspace() or n == '':
    print('White Space')
else:
    print('Special Character')