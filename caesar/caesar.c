#include <cs50.h>
#include <ctype.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

bool only_digits(string argv);
void rotate(char text, int key);



int main(int argc, string argv[])
{


//checking for number of cli

    if (argc == 2)
    {

        if (only_digits(argv[1]))
        {
            int key = atoi(argv[1]);
            string plain_text = get_string("plaintext: ");

            for (int i = 0; i < strlen(plain_text); i++)
            {
               rotate(plain_text[i], key);
            }
            printf("\n");
        }

        else
        {
            printf("Usage: ./caesar key\n");
            return 1;
        }
    }

    else
    {
        printf("incorrect number of arguments\n");
        return 1;
    }
}

//checks for digit in cli

bool only_digits(string argv)
{

    bool is_digit = true;
    int n = strlen(argv);

    for (int i = 0; i < n; i++)
    {
        if isdigit (argv[i])
        {
            is_digit = true;
        }

        else
        {
            is_digit = false;
        }
    }
    return is_digit;
}

//ciphering the text

void rotate(char p, int key)
{
    if isupper(p)
    {
       char c = (p - 'A' + key) % 26 + 'A';
       printf("%c", c);
    }

    else if islower(p)
    {
       char c = (p - 'a' + key) % 26 + 'a';
       printf("%c", c);
    }

    else
    {
        printf("%c", p);
    }
}
