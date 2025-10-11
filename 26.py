a=int(input('Введите стоимость: '))
c=a//5
if a%5!=0 and a%5!=3:
    c-=1
    d=(a-(c*5))//3
else:
    d=(a%5)//3
print(c, d)