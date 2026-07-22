import java.util.Scanner;

public class intsum{

 public static void main(String[] args){
  Scanner userInput = new Scanner(System.in);

  System.out.print("Enter first integer: ");
  int number1 = userInput.nextInt();

  System.out.print("Entet second integer: ");
  int number2 = userInput.nextInt();
  
  int square1 = number1 * number1;
  int square2 = number2 * number2;

  System.out.println("First interger Square is:" + square1);
  System.out.println("Second interger Square is:" + square2);

  int difference = square1 - square2;
  System.out.println("The difference is :" + difference);

  
   

}

}

