import java.util.Scanner;

public class ThreeInteger {
   public static void main (String[] args){
  
Scanner input = new Scanner(System.in);

System.out.print("Enter first Integer: ");
   int number1 = input.nextInt();
System.out.print("Enter second Integer: ");
   int number2 = input.nextInt();
System.out.print("Enter Third Integer: ");
   int number3 = input.nextInt();

 int sum = number1 + number2 + number3;
 int average = sum / 3;
 int product = number1 * number2 * number3;

  int smallest = number1;
   if (number2 < smallest) {
       smallest = number2;
    }
    if (number3 < smallest) {
       smallest = number3;
    }

  int largest = number1;
    if (number2 > largest) {
     largest = number2;
     }
     if (number3 > largest) {
       largest = number3;
        }

  System.out.println("Sum is " + sum);
  System.out.println("Average is " + average);
  System.out.println("Product is " + product);
  System.out.println("Smallest is " + smallest);
  System.out.println("Largest is " + largest);



    }
}

