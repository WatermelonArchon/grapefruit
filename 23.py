a=int(input('Введите число: '))
b=1
while True:
    if a==1:
        break
    else:
        if (((b**b)%a)==0):
            break
        else: 
            b+=1
print(b)