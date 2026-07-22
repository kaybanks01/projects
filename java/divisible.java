import java.util.Scanner;

public class divisible {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        int number;

   System.out.print("Enter a Number: ");
   number = input.nextInt();

   if (number % 3 == 0) {
       System.out.println(number + " is divisible by 3");
   } else {
       System.out.print(number + " is not divisble by 3");

      }
   }
}


