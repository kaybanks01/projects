print("checking if your digit is a palindromes")

number = input("Enter a five-digit integer: ")

if len(number)!= 5:
    print("Number must be five digits.")
else:
   
    first = number[0] 
    second = number[1] 
    third = number[2] 
    fourth = number[3]
    fifth = number[4] 

if first == fifth and second == fourth:
        print(number, "is a palindrome")
else:
        print(number, "is not a palindrome")