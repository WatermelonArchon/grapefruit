import math
n=int(input('Введите число: '))
z=1
for i in range(2, n+1):
    z+=math.factorial(i)
print(z)