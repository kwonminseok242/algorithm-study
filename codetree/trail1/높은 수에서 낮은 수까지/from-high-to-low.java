import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        // Please write your code here.
        Scanner sc = new Scanner(System.in);
        int a = sc.nextInt(); int b = sc.nextInt();
        
        if (a>b) {
            for (int i = a; i >=b; i--){
            System.out.printf("%d ",i);
            }
        }
        else if (a<b) {
            for (int i =b; i>=a; i--){
                System.out.printf("%d ",i);

            }
        }
        else {
            System.out.print(a);
        }
    }
}