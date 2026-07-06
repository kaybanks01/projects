def calculate_tax(income):
    if income <= 30000:
        return income * 0.15
    else:
        return (30000 * 0.15) + ((income - 30000) * 0.20)

for num in range(1, 4):
    name = input(f"Enter citizen {num}'s name: ")
    income = float(input(f"Enter {name}'s annual earnings (USD): "))

    tax = calculate_tax(income)

    print(f"\nCitizen: {name}")
    print(f"Earnings: ${income:,.2f}")
    print(f"Total Tax: ${tax:,.2f}\n")














































