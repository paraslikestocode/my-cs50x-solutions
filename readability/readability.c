#include <stdio.h>
#include <cs50.h>
#include <string.h>
#include <ctype.h>
#include <math.h>


int count_letters(string text);
int count_words(string text);
int count_sentences(string text);





int main(void)
{
     string text = get_string("Text: ");

     int letters = count_letters(text);
     int words = count_words(text);
     int sentences = count_sentences(text);


     float L = ((float) letters / words) * 100;

     float S = ((float) sentences / words) * 100;

     float index = 0.0588 * L - 0.296 * S - 15.8;


     if (index <= 1)
     {
      printf("Before Grade 1\n");
     }

     else if (index >= 16)
     {
      printf("Grade 16+\n");
     }

     else
     {
      printf("Grade %i\n" , (int) round(index));
     }
}



int count_letters(string text)
{     int letters = 0;
      int n = strlen(text);
      for (int i = 0; i < n; i++)

            if (isalpha(text[i]))
            {
                  letters++;
            }

      return letters;
}


int count_words(string text)
{     int space = 0;
      int n = strlen(text);
      for (int i = 0; i<n; i++)
      {
            if (isspace(text[i]))
            {
                  space++;

            }
      }
      return space + 1;
}

int count_sentences(string text)
{
      int sentences = 0;
      int n = strlen(text);
      for (int i = 0; i<n; i++)
      {
            if(text[i] == '.' ||text[i] == '?' || text[i] == '!')
            {
                  sentences++;
            }
      }
      return sentences;
}
