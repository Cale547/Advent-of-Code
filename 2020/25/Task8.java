
public class Task8 {
    static int doorPublicKey = 16915772;
    static int cardPublicKey = 18447943;    

    public static void main(String[] args) {
        long val = 1;
        int subjectNumber = 7;
        int modulus = 20201227;
        int doorPrivateKey = 0;
        int cardPrivateKey = 0;
        
        int keysFound = 0;
        //Calculate loop sizes
        //We assume that we will find one potential loop size each for the devices 
        //before we find two possible loop sizes for just one device.
        for (int i = 1; keysFound < 2; i++) {
            val *= subjectNumber;
            val = val % modulus;

            if (val == doorPublicKey) {
                System.out.println("Door's loop size = " + i);
                doorPrivateKey = i;
                keysFound++;
            }

            if (val == cardPublicKey) {
                System.out.println("Card's loop size = " + i);
                cardPrivateKey = i;
                keysFound++;
            }
        }

        //Calculates the encryption key in both ways and prints them to make sure they are the same.
        val = 1;
        for (int i = 0; i < doorPrivateKey; i++) {
            val *= cardPublicKey;
            val %= modulus;
        }
        System.out.println("Door calculated encryption key to be: " + val);
        
        val = 1;
        for (int i = 0; i < cardPrivateKey; i++) {
            val *= doorPublicKey;
            val %= modulus;
        }
        System.out.println("Card calculated encryption key to be: " + val);
    }
}