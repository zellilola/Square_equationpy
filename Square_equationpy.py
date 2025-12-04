import math

a = float(input('Введите а: '))
b = float(input('Введите b: '))
c = float(input('Введите c: '))

if a == 0:
    if b == 0:
        print('Уравнение не имеет решений')
    else:
        x = -c/b
        print('Решение линейного уравнения: x=', x)
else:
    D = b**2-4*a*c

    if D > 0:
        x1 = (-b + math.sqrt(D)) / (2*a)
        x2 = (-b - math.sqrt(D)) / (2*a)
        print('Два корня: ')
        print('x1 = ', x1)
        print('x2 = ', x2)
    elif  D == 0:
        x = -b / (2*a)
        print('Один корень')
        print('x = ', x)
    else:
        print('Корней нет (дискриминант < 0).')