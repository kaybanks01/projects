principal = 1000   
rate = 0.07       

print(f'{"Year":>6}{"Amount":>15}')

for year in range(1, 31):
    amount = principal * (1 + rate) ** year
    print(f'{year:>6}${amount:>14.2f}')