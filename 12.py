b=int(input('Введите кол-во арбузов: '))
a=input('Введите массу арбузов: ').split()
for i in range(0, b):
    a[i]=int(a[i])
print(min(a), max(a))