//write a program to create employee class has data member like EID and EName, Salary.
//a manager class also has data member like MID, MName, Manager salary and department name. 
//display the data of both classes... 
import java.util.Scanner;
// import java.util.*;


class Employee {
    private int EID;
    private String EName;
    private double Salary; 

    public void getEmployeeData(Scanner sc) {
        System.out.print("Enter Employee ID: ");
        EID = sc.nextInt();
        sc.nextLine();

        System.out.print("Enter Employee Name: ");
        EName = sc.nextLine();

        System.out.print("Enter Employee Salary: ");
        Salary = sc.nextDouble();
    }

    public void displayEmployeeData() {
        System.out.println("\nEmployee table below");
        System.out.println("ID     : " + EID);
        System.out.println("Name   : " + EName);
        System.out.println("Salary : " + Salary);
    }
}
class Manager {
    private int MID;
    private String MName;
    private double ManagerSalary;
    private String DepartmentName;

    public void getManagerData(Scanner sc) {
        System.out.print("\nEnter Manager ID: ");
        MID = sc.nextInt();
        sc.nextLine(); 

        System.out.print("Enter Manager Name: ");
        MName = sc.nextLine();

        System.out.print("Enter Manager Salary: ");
        ManagerSalary = sc.nextDouble();
        sc.nextLine();

        System.out.print("Enter Department Name: ");
        DepartmentName = sc.nextLine();
    }

    
    public void displayManagerData() {
        System.out.println("\n--- Manager Details ---");
        System.out.println("ID         : " + MID);
        System.out.println("name       : " + MName);
        System.out.println("salary     : " + ManagerSalary);
        System.out.println("department : " + DepartmentName);
    }
}
public class CompanyRecords {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        Employee emp = new Employee();
        Manager mgr = new Manager();
        emp.getEmployeeData(sc);
        mgr.getManagerData(sc);
        emp.displayEmployeeData();
        mgr.displayManagerData();

        sc.close();
    }
}
