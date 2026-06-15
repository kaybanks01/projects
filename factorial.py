number = int(input('Enter a nonnegative integer: '))

if number < 0:
    print('Invalid input! Please enter a nonnegative integer.')

else:
    factorial = 1

    for i in range(1, number + 1):
        factorial = factorial * i

    print(f'{number}! = {factorial}')