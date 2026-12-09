import java.util.Scanner;
import java.util.stream.IntStream;

public class Main {
    public static void main(String[] args) {
        // Please write your code here.
        Scanner sc = new Scanner(System.in);

        int a = sc.nextInt(), b = sc.nextInt(), c = sc.nextInt();
        int min = IntStream.of(a,b,c).min().getAsInt();
        
        if (a==min) {
            System.out.printf("%d ",1);
        }
        else {
            System.out.printf("%d ",0);
        }

        if (a==b && b==c) {
            System.out.printf("%d",1);
        }
        else {
            System.out.printf("%d",0);
        }
    }
}