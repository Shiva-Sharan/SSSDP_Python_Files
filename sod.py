from functions import table

import os
n = int(input('Enter the number of you want : ')) # How  to  read  value  of  'n'
# How  to  print  tables  1  to  'n'   one  at  a  time  but  not  all  simitaneously
for i in range(1, n+1):
    table(i)
    os.system('pause')
    os.system('cls')