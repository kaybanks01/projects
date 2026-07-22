import java.util.Scanner;

public class Compare{

 public static void main(String[] args){
  Scanner userInput = new Scanner(System.in);

  System.out.print("Enter an integer: ");
  int number = userInput.nextInt();
  
  int square = number * number;
  System.out.println("The square is: " + square);
  
  if(square > 100){
   System.out.println("The square is greater than 100");
  }
  else if(square < 100){
   System.out.println("The square is less than 100");
  }
  else{
   System.out.println("The square is equal to 100");
  }
 }
}