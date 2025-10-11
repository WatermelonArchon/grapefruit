b=int(input('Введите кол-во мостов: '))
a=input('Введите высоту мостов: ').split()
c=0
for i in range(0, b):
    a[i]=int(a[i])
    if a[i]<=437:
        c=i+1
        break
if c==0:
    print('No crash')
else:
    print('Crash ',c)
