total_miles = 0
total_gallons = 0

gallons = float(input('Enter the gallons used (-1 to end): '))

while gallons != -1:
    
    miles = float(input('Enter the miles driven: '))
   
    mpg = miles / gallons
 
    print(f'The miles/gallon for this tank was {mpg:.6f}')
   
    total_miles = total_miles + miles
    total_gallons = total_gallons + gallons
 
    gallons = float(input('\nEnter the gallons used (-1 to end): '))

overall_mpg = total_miles / total_gallons
print(f'\nThe overall average miles/gallon was {overall_mpg:.6f}')