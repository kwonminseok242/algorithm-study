import java.util.Scanner;
public class Main {
    public static void main(String[] args) {
        // Please write your code here.
        Scanner sc = new Scanner(System.in);
        int countA = 0;
        for (int i=0; i<3; i++){
            String signal = sc.next();
            int temp = sc.nextInt();
            if ("Y".equals(signal) && temp >= 37){
                countA += 1;
            }
        }
        if (countA >= 2){
            System.out.println("E");
        }
        else {
            System.out.println("N");
        }

    }
}