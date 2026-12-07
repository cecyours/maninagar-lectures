#include <stdio.h>

void main()
{
    int a[3][2][3] = {
        {
            1, 2, 3,
            4, 5, 6
        },
        {
            7, 8, 9,
            10, 11, 12
        },
        {
            13, 14, 15,
            16, 17, 18
        }
    };
    int i, j, k;

    printf(":------------------------\n");
    for ( i = 0; i < 3; i++)
    {
        /* code */
        for ( j = 0; j < 2; j++)
        {
            /* code */
            for ( k = 0; k < 3; k++)
            {
                /* code */
                printf("%d", a[i][j][k]);
            }
            printf("\n");
        }
        printf("------------\n");
    }
    
    
}