a=input('Введите числа: ').split()
b=[-1000000000000]
c=[100000000000000]
for i in range(0, len(a)):
    a[i]=int(a[i])
    if i%2==1:
        b.append(a[i])
    else:
        c.append(a[i])
print(b)
print(c)
print(max(b)+min(c))
