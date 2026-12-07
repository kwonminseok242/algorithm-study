import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        // Please write your code here.
        Scanner sc = new Scanner(System.in);
        int a = sc.nextInt(); int b = sc.nextInt();
        if (a<b){
            System.out.printf("%d",1);
        }
        else {
            System.out.printf("%d",0);

        }

        if (a==b){
            System.out.printf(" %d",1);

        }
        else {
            System.out.printf(" %d",0);
        }
    }
}