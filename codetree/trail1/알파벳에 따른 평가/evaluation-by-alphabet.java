import java.util.Scanner;
public class Main {
    public static void main(String[] args) {
        // Please write your code here.
        Scanner sc = new Scanner(System.in);
        String ch = sc.next();
        if (ch.equals("S")) {
            System.out.println("Superior");
        }
        else if (ch.equals("A")) {
            System.out.println("Excellent");
        }
        else if (ch.equals("B")) {
            System.out.println("Good");
        }
        else if (ch.equals("C")) {
            System.out.println("Usually");
        }
        else if (ch.equals("D")) {
            System.out.println("Effort");
        }
        else {
            System.out.println("Failure");
        }
    }
}