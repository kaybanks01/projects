def calculate_balance(beginning_balance, charges, credits):
    return beginning_balance + charges - credits


def check_credit_limit(new_balance, credit_limit):
    if new_balance > credit_limit:
        return "Credit limit exceeded"
    return "Within credit limit"


account_number = int(input("Enter account number: "))
beginning_balance = int(input("Enter beginning balance: "))
charges = int(input("Enter total charges: "))
credits = int(input("Enter total credits: "))
credit_limit = int(input("Enter allowed credit limit: "))

new_balance = calculate_balance(beginning_balance, charges, credits)

print("Account Number:", account_number)
print("New Balance:", new_balance)

result = check_credit_limit(new_balance, credit_limit)
print(result)

   