x=(input('Введите 3 числа: ')).split()
a=int(x[0])
b=int(x[1])
c=int(x[2])
if a<=100 and b<=100 and c<=10**6:
    if a*b==c:
        print('Y')
    else: 
        print('N')