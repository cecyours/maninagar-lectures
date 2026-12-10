#include <stdio.h>
#include <string.h>

void main()
{
    char str[100];

    printf("enter a string: ");
    scanf("%s", str);

    strupr(str);
    
    printf("String: %s\n", str);

}