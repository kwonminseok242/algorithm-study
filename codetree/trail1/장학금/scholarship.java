import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        // Please write your code here.
        Scanner sc = new Scanner(System.in);
        int mid = sc.nextInt(); int fi = sc.nextInt();

        if (mid >= 90) {
            if (fi >= 95) {
                System.out.println("100000");
            }
            else if (fi >= 90){
                System.out.println("50000");
            }
            else {
                System.out.println(0);
            }
        }
        else {
            System.out.println(0);
        }
    }
}