def is_armstrong_number(number):
    original = number
    l = len(str(number))
    a = 0

    while number > 0:
        r = number % 10
        a = a + r ** l
        number = number // 10

    return a == original