#include <cs50.h>
#include <stdio.h>

// copy the prototype of all the functions here

int calculate_quarters(int cents);
int calculate_dimes(int cents);
int calculate_nickels(int cents);
int calculate_pennies(int cents);

int main()
{
    // ask for change owed and reject any invalid input
    int cents;
    do
    {
        cents = get_int("Change Owed: ");
    }
    while (cents < 0);

    // Calculate how many coins you should give customer

    int quarters = calculate_quarters(cents);
    cents = cents - (quarters * 25);

    int dimes = calculate_dimes(cents);
    cents = cents - (dimes * 10);

    int nickels = calculate_nickels(cents);
    cents = cents - (nickels * 5);

    int pennies = calculate_pennies(cents);

    // print total Coins

    int total_coins = quarters + dimes + nickels + pennies;
    printf("%i\n", total_coins);
}
// Calculate how many quarters you should give customer
int calculate_quarters(int cents)
{
    int quarters = 0;
    while (cents >= 25)
    {
        quarters++;
        cents = cents - 25;
    }
    return quarters;
}

// Calculates how many dimes you should give customer
int calculate_dimes(int cents)
{
    int dimes = 0;
    while (cents >= 10)
    {
        dimes++;
        cents = cents - 10;
    }
    return dimes;
}

// Calculates how many nickels you should give customer
int calculate_nickels(int cents)
{

    int nickels = 0;
    while (cents >= 5)
    {
        nickels++;
        cents = cents - 5;
    }
    return nickels;
}

// Calculates how many pennies you should give customer

int calculate_pennies(int cents)
{

    int pennies = 0;
    while (cents >= 1)
    {
        pennies++;
        cents = cents - 1;
    }
    return pennies;
}
