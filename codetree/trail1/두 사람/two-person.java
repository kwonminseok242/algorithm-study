import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        int age1 = sc.nextInt();
        String sex1 = sc.next();
        int age2 = sc.nextInt();
        String sex2 = sc.next();

        boolean person1Ok = (age1 >= 19) && sex1.equals("M");
        boolean person2Ok = (age2 >= 19) && sex2.equals("M");

        if (person1Ok || person2Ok) {
            System.out.println(1);
        } else {
            System.out.println(0);
        }
    }
}