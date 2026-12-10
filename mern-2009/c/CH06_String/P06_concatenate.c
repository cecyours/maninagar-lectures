#include <stdio.h>
#include <string.h>

void main()
{
    char str1[100], str2[100];

    printf("Enter first name: ");
    scanf("%s", str1);

    printf("Enter last name: ");
    scanf("%s", str1);

    strcat(str1, " ");
    strcat(str1, str2);

    printf("hello %s\n", str1);

}