def sum_num(num_one, num_two, num_three):
    return num_one * num_two * num_three

num_one = int(input("Enter first number: "))
num_two = int(input("Enter second number: "))
num_three = int(input("Enter third number: "))

result = sum_num(num_one, num_two, num_three)
print("sum_num:", result) 