public static void main(String[] args) {
    for (Integer i = 0; i < 5; i++) {
        for (Integer j = 0; j < 5 - 1 - i; j++) {
            System.out.print(" "); }
        for (Integer j = 0; j < 2 * i + 1; j++) {
            System.out.print(j % 2 == 0 ? "+" : "*"); }
        System.out.println(); }
    System.out.print("    |    "); 
}
