for row in range(1, 10):

    for col in range(row):
        print('*', end='')
    for space in range(9 - row):
        print(' ', end='')

    print('   ', end='')

    for col in range(9 - row + 1):
        print('*', end='')
    for space in range(row - 1):
        print(' ', end='')

    print('   ', end='')

    for space in range(9 - row):
        print(' ', end='')
    for col in range(row):
        print('*', end='')

    print('   ', end='')

    for space in range(row - 1):
        print(' ', end='')
    for col in range(9 - row + 1):
        print('*', end='')

       print()