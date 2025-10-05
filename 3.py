a=input('Введите числа: ').split()
for i in range(0, 3):
    a[i]=int(a[i])
if a[i]>0 and a[i]<=10**100:
    if a[0]>=a[1] and a[0]>=a[2]:
        print(a[0])
    elif a[1]>=a[0] and a[1]>=a[2]:
        print(a[1])
    else:
        print(a[2])