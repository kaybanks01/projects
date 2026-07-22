import java.util.Scanner;

public class negative {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        int number;
        int negativeCount = 0;
        int positiveCount = 0;
        int zeroCount = 0;

        System.out.print("Enter five numbers: ");

        for (int i = 0; i < 5; i++) {
            number = input.nextInt();

            if (number < 0) {
                negativeCount++;
            } else if (number > 0) {
                positiveCount++;
            } else {
                zeroCount++;
            }
        }

        System.out.println("Negative numbers: " + negativeCount);
        System.out.println("Positive numbers: " + positiveCount);
        System.out.println("Zeros: " + zeroCount);
    }
}