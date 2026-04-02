#include <stdio.h>
#include <string.h>

int main() {

    char item[50] = "";
    int quantity = 0;
    float price = 0.0f;
    float total = 0.0f;

    printf("Enter item name: ");
    fgets(item, sizeof(item), stdin);
    item[strcspn(item, "\n")] = '\0'; // removes newline

    printf("Item price: ");
    scanf("%f", &price);

    printf("Item quantity: ");
    scanf("%d", &quantity);

    total = price * quantity;

    printf("\nYou bought %d %s/s \n", quantity, item);
    printf("\nThe total is:  %.2f\n €", total);

    return 0;
}
