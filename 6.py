x=(input('Введите 3 числа: ')).split()
for i in range(0, len(x)):
    x[i]=int(x[i]) 
a=min(x)
b=max(x)
print (b-a)