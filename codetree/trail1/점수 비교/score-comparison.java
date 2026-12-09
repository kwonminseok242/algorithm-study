import java.util.Scanner;
public class Main {
    public static void main(String[] args) {
        // Please write your code here.
        Scanner sc = new Scanner(System.in);
        int am = sc.nextInt(), ae = sc.nextInt();
        int bm = sc.nextInt(), be = sc.nextInt();

        if (am > bm && ae > be) {
            System.out.println(1);
        }
        else {
            System.out.println(0);
        }
    }
}