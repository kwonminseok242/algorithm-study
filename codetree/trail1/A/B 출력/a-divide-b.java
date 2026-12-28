import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        // Please write your code here.
        Scanner sc = new Scanner(System.in);
        long a = sc.nextInt(); long b = sc.nextInt();

        System.out.print((a/b)+".");
        long r = a%b;
        for (int i = 0; i < 20; i++) {
            r *= 10;
            System.out.print((r/b));
            r%=b;
        }

    }
}