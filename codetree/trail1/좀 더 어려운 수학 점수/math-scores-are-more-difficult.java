import java.util.Scanner;
public class Main {
    public static void main(String[] args) {
        // Please write your code here.
        Scanner sc = new Scanner(System.in);
        int mathA = sc.nextInt(); int EA = sc.nextInt(); int mathB = sc.nextInt();  int EB = sc.nextInt();
        if (mathA > mathB) {
            System.out.println("A");
        }
        else if (mathA == mathB) {
            if (EA > EB) {
                System.out.println("A");
            }
            else {
                System.out.println("B");
            }
        }
        else {
            System.out.println("B");
        }
    }
}