a=input('Введите числа: ').split()
for i in range(0, 2):
    a[i]=int(a[i])
print((a[0]**a[1])%10)