import java.util.Scanner;
public class Main {
    public static void main(String[] args) {
        // Please write your code here.
        Scanner sc = new Scanner(System.in);
        int b = sc.nextInt(); int a = sc.nextInt();
        while (b >= a) {
            if (b%2==0) {
                System.out.printf("%d ",b);
            }
            b--;
        }

    }
}