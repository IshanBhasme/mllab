#include <stdio.h>
#include <pthread.h>

#define MAX 10

int A[MAX][MAX], B[MAX][MAX], C[MAX][MAX];
int r1, c1, r2, c2;

typedef struct {
    int row, col;
} Cell;

void *multiply(void *arg) {
    Cell *p = (Cell *)arg;

    int i = p->row;
    int j = p->col;

    C[i][j] = 0;

    for (int k = 0; k < c1; k++)
        C[i][j] += A[i][k] * B[k][j];

    return NULL;
}

int main() {
    pthread_t t[MAX * MAX];
    Cell cell[MAX * MAX];
    int count = 0;

    printf("Enter rows and columns of A: ");
    scanf("%d%d", &r1, &c1);

    printf("Enter rows and columns of B: ");
    scanf("%d%d", &r2, &c2);

    if (c1 != r2 || r1 > MAX || c1 > MAX ||
        r2 > MAX || c2 > MAX ||
        r1 < 1 || c1 < 1 || r2 < 1 || c2 < 1) {
        printf("Multiplication not possible\n");
        return 0;
    }

    printf("Enter Matrix A:\n");
    for (int i = 0; i < r1; i++)
        for (int j = 0; j < c1; j++)
            scanf("%d", &A[i][j]);

    printf("Enter Matrix B:\n");
    for (int i = 0; i < r2; i++)
        for (int j = 0; j < c2; j++)
            scanf("%d", &B[i][j]);

    for (int i = 0; i < r1; i++) {
        for (int j = 0; j < c2; j++) {
            cell[count].row = i;
            cell[count].col = j;

            pthread_create(&t[count], NULL,
                           multiply, &cell[count]);
            count++;
        }
    }

    for (int i = 0; i < count; i++)
        pthread_join(t[i], NULL);

    printf("Result Matrix:\n");

    for (int i = 0; i < r1; i++) {
        for (int j = 0; j < c2; j++)
            printf("%d ", C[i][j]);

        printf("\n");
    }

    return 0;
}