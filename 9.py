x=int(input('Введите число '))
a=int(x/1000) #первая половина
b=x%1000 #вторая
print(a)
print(b)
if (a//100+(a//10)%10+a%10)==(b//100+(b//10)%10+b%10):
    print('YES')
else:
    print('NO')