a=int(input('Введите число: '))
b=1
for i in range(1, a):
    if a%i==0:
        b+=1
print(b)