#include <stdio.h>
#include <string.h>

//function prototypes
void checkBalance(float balance);
float deposit();
float withdraw(float balance);


int main(){

    int choice = 0;
    float balance = 0.0f;

    printf("*** WELCOME TO THE ATM ***");

    do{
        printf("\nSelect action:\n");
        printf("\n1. Check Current Balance\n");
        printf("2. Deposit\n");
        printf("3. Withdraw\n");
        printf("4. Exit\n");
        
        printf("Enter your choice: ");
        scanf("%d", &choice);

        switch (choice)
        {
        case 1:
            checkBalance(balance);
            break;
        case 2:
            balance += deposit();
            break;
        case 3:
            balance -= withdraw(balance);
            break;
        case 4:
            printf("\nYou exited the program\n");
            break;
        default:
            printf("\nInvalid input. Choose option 1 - 4\n");
            break;
        }
    }while(choice != 4);

    return 0;
}


void checkBalance(float balance){
    printf("\nCurrent balance is: %.2f e\n", balance);

}


float deposit(){
    float amount = 0.0f;

    printf("\nEnter amount to be deposited: ");
    scanf("%f", &amount);

    if(amount < 0){
        printf("ERROR!: Invalid amount\n");
        return 0.0f;
    }
    else {
        printf("%.2f e has been deposited to your account\n", amount);
        return amount;
    }
    
}


float withdraw(float balance){
    float amount = 0.0f;

    printf("Enter amount to be withdrawn: ");
    scanf("%f", &amount);

    if(amount < 0) {
        printf("ERROR!: Invalid amount\n");
        return 0.0f;
    } 
    else if(amount > balance) {
        printf("Insufficient funds. Your balance is %.2f e\n", balance);
        return 0.0f;
    }
    else{
        printf("%.2f e has been withdrawn from your account\n", amount);
        return amount;
    }
}
