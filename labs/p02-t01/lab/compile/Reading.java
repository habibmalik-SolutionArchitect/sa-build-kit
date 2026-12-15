public class Reading {
    static String toM3(long litres) {
        return litres / 1000 + "." + String.format("%03d", litres % 1000);
    }
    public static void main(String[] args) {
        System.out.println(toM3(472345));
    }
}
