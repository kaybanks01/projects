import java.util.Scanner;

public class largint{
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        int number;
        int largest;
        int smallest;

        System.out.print("Enter five integers: ");

        number = input.nextInt();
        largest = number;
        smallest = number;

        for (int i = 1; i < 5; i++) {
            number = input.nextInt();

            if (number > largest) {
                largest = number;
            }

            if (number < smallest) {
                smallest = number;
            }
        }

        System.out.println("Largest integer is: " + largest);
        System.out.println("Smallest integer is: " + smallest);
    }
}