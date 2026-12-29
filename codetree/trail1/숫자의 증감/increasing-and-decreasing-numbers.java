import java.util.Scanner;
public class Main {
    public static void main(String[] args) {
        // Please write your code here.
        Scanner sc = new Scanner(System.in);
        String c = sc.next(); int n = sc.nextInt();
        if (c.equals("A")) {
            for (int i =1; i <= n; i++) {
                System.out.printf("%d ",i);
            }
        }
        else if (c.equals("D")) {
            for (int i = n; i >=1; i--) {
                System.out.printf("%d ",i);
            }
        }
    }
}