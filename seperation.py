number = int(input('Enter a five-digit integer: '))

if number >= 10000 and number <= 99999:

    temp = number
 
    digits = []
   
    for count in range(5):
        # get leftmost digit
        digit = temp // (10 ** (4 - count))
        digits.append(digit)
       
        temp = temp % (10 ** (4 - count))
 
    print(f'{digits[0]}   {digits[1]}   {digits[2]}   {digits[3]}   {digits[4]}')

else:
    print('Invalid input! Please enter exactly 5 digits.')