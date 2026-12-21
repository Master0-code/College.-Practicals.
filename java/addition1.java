class addition1 {
    int a;
    int b;
    int c;

    addition1() {
        a = 0;
        b = 0;
        c = a + b;
    }

    addition1(int x, int y) {
        a = x;
        b = y;
        c = a + b;
    }

    void display() {
        System.out.println("this is C" + c);
        System.out.println("created");
    }

    public static void main(String args[]) {
        addition1 a1 = new addition1();
        addition1 a2 = new addition1(10, 20);

        a1.display();
        a2.display();
    }
}
