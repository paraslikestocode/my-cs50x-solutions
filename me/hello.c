#include <cs50.h>
#include <stdio.h>

// Asks the user for their name and says hello to them
int main(void)
{
    string name = get_string("What's your name: ");
    printf("hello, %s\n", name);
}
