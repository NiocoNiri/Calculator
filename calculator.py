import time

def get_numbers():
    a = int(input("Введите первое число: "))
    b = int(input("Введите второе число: "))
    return a, b
def summa():
    a, b = get_numbers()
    print(a + b)
    return (a+b)
def vichet():
    a, b = get_numbers()
    print (a - b)
    return (a-b)
def umnojenie():
    a, b = get_numbers()
    print (a * b)
    return (a*b)
def delenie():
    a, b = get_numbers()
    if b == 0:
        print("Ошибка: деление на ноль!")
        return None
    print (int(a // b))
    return (int(a//b))
def main():
    while True:
        print ('='*40)
        print("меню:", '\n', '1 Сложение', '\n', '2 Вычитание', '\n', '3 Умножение', '\n', '4 Деление', '\n', "5 История", '\n', '0 Завершить программу')
        try:
            m = int(input("Выберите действие "))
        except:
            print("Введите число")
            continue
        if m == 1:
            bd.append(summa())
            print(bd)
            time.sleep(1)
        elif m == 2:
            bd.append(vichet())
            time.sleep(1)
        elif m == 3:
            bd.append(umnojenie())
            time.sleep(1)
        elif m == 4:
            bd.append(delenie())
            time.sleep(1)
        elif m == 5:
            print("История:", '\n', bd)
            time.sleep(1)
        elif m == 0:
            break

bd = []
main()