number = int(input('Введите число '))
original = number
last_digit = original % 10

count_3 = 0
count_last = 0
count_even = 0
sum_over_5 = 0
product_over_7 = 1
count_over_7 = 0
count_0_5 = 0

while original > 0:
    digit = original % 10
    temp = digit

    while temp > 0:
        if digit == 3:
            count_3 += 1
        if digit == last_digit:
            count_last += 1
        if digit % 2 == 0:
            count_even += 1
        if digit > 5:
            sum_over_5 += digit
        if digit > 7:
            product_over_7 *= digit
            count_over_7 += 1
        if digit == 0 or digit == 5:
            count_0_5 += 1
        break

    original //= 10

if count_over_7 == 0:
    product_over_7 = 0

print(f'Количество цифр 3 {count_3}')
print(f'Количество последних цифр {count_last}')
print(f'Количество четных цифр {count_even}')
print(f'Сумма цифр больше 5 {sum_over_5}')
print(f'Произведение цифр больше 7 {product_over_7}')
print(f'Количество цифр 0 и 5 {count_0_5}')