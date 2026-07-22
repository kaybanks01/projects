import java.util.Scanner;

public class Muiltiple {
  public static void main(String[] args) {
     Scanner input = new Scanner(System.in);

      System.out.print("Enter first integer: ");
      int num1 = input.nextInt();

      System.out.print("Enter second integer: ");
      int num2 = input.nextInt();

      int tripled = num1 + num1 + num1;
      int doubled = num2 + num2;

      if (tripled % doubled == 0) 
       {
          System.out.println(tripled + " is a multiple of " + num2);
      } else {
          System.out.println(tripled + " is not a multiple of " + num2);
        }
    }
}