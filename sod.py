def sod(number):
    string = str(number)
    sum = 0
    while len(string) > 1:
        for i in string:
            sum += int(i)
        
        string = str(sum)
        if sum > 9:
            sum = 0
    return sum

if __name__ == '__main__':
    number = int(input('Enter any number : '))
    sod(number)