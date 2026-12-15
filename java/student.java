import java.util.Scanner;

public class student {
    int sid;
    String sname;
    void getdata()
    {
        Scanner sc= new Scanner(System.in);
        System.out.println("enter S ID");
        sid = sc.nextInt();
        System.out.println("Enter S name");
        sname=sc.next();
    }
    void putdata()
    {
        System.out.println("S IDis :"+sid);
        System.out.println("sname is:"+sname);
    }

}
class teacher extends student
{
    int tid = 5;
    String tname = krisna;
    void get()
    {
        System.out.println("T ID is:" +tid);
        System.out.println("T name is:"+tname);
    }
}
class inheritanceex
{
    public static void main(String s[])
    {
        teacher t1=new teacher();
        t1.getdata();
        t1.putdata();
        t1.get();
        t1.put();
    }
}
