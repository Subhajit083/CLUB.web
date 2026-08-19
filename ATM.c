#include <stdio.h>

int main() {
    float balance = 0;
    int Pin = 1234;
    int enteredPin;
    int choice;
    float amount;
    int attempts = 3;

    printf("Welcome to the ATM!\n");

    while (attempts > 0) {
        printf("Enter your PIN: ");
        scanf("%d", &enteredPin);

        if (enteredPin == Pin) {
            printf("PIN correct. Loading menu...\n");
            break; // Exit PIN validation loop
        } else {
            attempts--;
            printf("Incorrect PIN. You have %d attempts remaining.\n", attempts);
        }
    }

    if (attempts == 0) {
        printf("Too many incorrect attempts. Exiting.\n");
        return 0;
    }

    // Main ATM menu loop
    do {
        printf("\nATM Menu:\n");
        printf("1. Check Balance\n");
        printf("2. Withdraw\n");
        printf("3. Deposit\n");
        printf("4. change pin\n");
        printf("5. Exit\n");
        printf("Enter your choice: ");
        scanf("%d", &choice);

        switch (choice) {
            case 1:
                printf("Your current balance is: $%.2f\n", balance);
                break;
            case 2:
                printf("Enter amount to withdraw: ");
                scanf("%f", &amount);
                if (amount > 0 && amount <= balance) {
                    balance -= amount;
                    printf("Withdrawal successful. New balance: $%.2f\n", balance);
                } else if (amount <= 0) {
                    printf("Invalid withdrawal amount.\n");
                } else {
                    printf("Insufficient balance.\n");
                }
                break;
            case 3:
                printf("Enter amount to deposit: ");
                scanf("%f", &amount);
                if (amount > 0) {
                    balance += amount;
                    printf("Deposit successful. New balance: $%.2f\n", balance);
                } else {
                    printf("Invalid deposit amount.\n");
                }
                break;
            case 4:
                int cp1,np,cp2;
                printf("Enter the current Pin:");
                scanf("%d",&cp1);
                if(cp1==Pin){
                    printf("Enter the New Pin:");
                    scanf("%d",&np);
                    printf("Cofirm the New Pin:");
                    scanf("%d",&cp2);
                    if(np==cp2){
                        Pin=np;
                        printf("Pin changed Successfully..");
                    }
                    else{
                        printf("Pin changed failed..");
                    }
                }
                break;
            case 5:
                printf("Thank you for using the ATM. Goodbye!\n");
                break;
            default:
                printf("Invalid choice. Please try again.\n");
        }
    }
       while(choice!=4);
 return 0;
}